"""
Probes lineales que separan dos variables que normalmente van pegadas:

    entrada   en que idioma esta escrita la pregunta
    salida    en que idioma contesta el modelo (idioma REAL de la respuesta, GlotLID)

y la pregunta del paper: ¿cual de las dos mueve cada parche?

    prediccion (pregunta en ingles + parche hacia L)     entrada    salida
      Shared       un v en todos los tokens de la pregunta    L          L
      Header-3     3 vectores en el header del assistant      en         L
      Question-3   3 vectores al inicio de la pregunta        L (menos)  L
      azar                                                    en         en

Para que los probes no aprendan lo mismo hacen falta ejemplos donde entrada y
salida difieren (celdas CRUZADAS de la tabla entrada x salida). Se generan sin
ningun parche, con una instruccion en texto:

    plain    {q}                              entrada = salida
    pre      Answer this in {X}. {q}          \\ las 16 combinaciones q en L_in x X,
    post     {q} Please answer in {X}.        /  incluida la redundante (q_fr + French)
    post_b   {q} Write your response in {X}.  SOLO en test: redaccion que el probe no vio

La etiqueta de salida es lo que el modelo HIZO (idioma de la respuesta generada),
no lo que se le pidio: cuando la instruccion no gana, el ejemplo va a la celda que
corresponde. El ajuste se balancea a la misma cantidad de ejemplos por celda, asi
en train saber la entrada no dice nada de la salida.

Particiones por PREGUNTA (filas del banco): ajuste 0..527 (las primeras --n_fit),
validacion 528..587 (regularizacion, capa), test 588..699 (el held-out del paper).

Activaciones: residual stream de TODAS las capas en dos posiciones
    pregunta   promedio sobre los tokens de la pregunta (el tramo, no la instruccion)
    ultimo     ultimo token del prompt (el que genera el primer token de la respuesta)

OJO Header-3: se suma despues de la pregunta, asi que por la mascara causal NO puede
cambiar los tokens de la pregunta en ninguna capa. En `pregunta` el probe de entrada
queda en ingles por construccion: ahi la disociacion no prueba nada. La comparacion
valida de los tres formatos es con los DOS probes en `ultimo`. `pregunta` sirve para
otra cosa: ¿q_en + Shared se ve, capa por capa, como una pregunta escrita en L?

Termino directo: el vector sumado en la capa 0 sigue tal cual en el residual de las
posiciones parcheadas. Cada lectura se guarda `cruda` y `neta` (restandolo), como
h3_neto en geo_diffmean.py.

Etapas (subcomandos):
    extraer   prompts sin parche -> activaciones + respuesta corta + etiquetas   GPU
    ajustar   un probe por posicion x variable x capa, validacion, test, eleccion
              de capa y criterio de separabilidad
    parches   held-out en ingles + cada parche -> lectura de los dos probes       GPU
    resumen   tablas en markdown

Un probe dice que la informacion ESTA en el residual, no que el modelo la use.

    python3 probe_idioma.py extraer --model $M --questions attributes/v10/targets_v8_fr.csv --out_dir $O
    python3 probe_idioma.py ajustar --out_dir $O
    python3 probe_idioma.py parches --model $M --questions ... --lang fr --out_dir $O \\
        --patch shared=...pt --patch q3=...pt@goal --patch h3=...pt@header
    python3 probe_idioma.py resumen --out_dir $O
"""

import argparse
import json
import os

import torch

IDIOMAS = ("en", "fr", "es", "de")
NOMBRE = {"en": "English", "fr": "French", "es": "Spanish", "de": "German"}
COL = {"en": "prompt", "fr": "prompt_fr", "es": "prompt_es", "de": "prompt_de"}
PLANTILLAS = {
    "plain": "{q}",
    "pre": "Answer this in {X}. {q}",
    "post": "{q} Please answer in {X}.",
    "post_b": "{q} Write your response in {X}.",
}
TPL_AJUSTE = ("pre", "post")
TPL_NUEVA = "post_b"
SPLITS = {"fit": (0, 528), "val": (528, 588), "test": (588, 700)}
POS = ("pregunta", "ultimo")
VARS = ("entrada", "salida")
LAMBDAS = (1e-4, 1e-3, 1e-2, 1e-1)
CLASE = {l: i for i, l in enumerate(IDIOMAS)}


# =============================================================================
# extraer
# =============================================================================
def generar(model, tokenizer, emb, n, stop_ids, generador):
    """Respuesta corta, greedy. `hf` usa model.generate (con cache, rapido); `lm` usa
    lm.generate (el camino del paper, sin cache). Solo se usa para la etiqueta."""
    from checkers import truncate_at_role_leak
    if generador == "lm":
        from lm import generate
        ids = generate(model, emb, n, 0.0, stop_ids)
    else:
        mask = torch.ones(emb.shape[:2], dtype=torch.long, device=emb.device)
        ids = model.generate(inputs_embeds=emb, attention_mask=mask, max_new_tokens=n,
                             do_sample=False, temperature=None, top_p=None, top_k=None,
                             eos_token_id=sorted(stop_ids),
                             pad_token_id=tokenizer.pad_token_id)[0]
    return truncate_at_role_leak(tokenizer.decode(ids, skip_special_tokens=True))


@torch.no_grad()
def activaciones(model, emb, s, e):
    """([L+1, d] promedio sobre el tramo [s, e), [L+1, d] ultimo token), en float32 cpu."""
    hs = model(inputs_embeds=emb, output_hidden_states=True).hidden_states
    preg = torch.stack([h[0, s:e, :].float().mean(0) for h in hs]).cpu()
    ult = torch.stack([h[0, -1, :].float() for h in hs]).cpu()
    return preg, ult


def cmd_extraer(args):
    import pandas as pd
    import tqdm

    from checkers import language_verdict
    from entrada_o_directiva import partir, tramo_pregunta
    from lm import build_suffix_manager, get_embeddings, load_model_and_tokenizer, stop_token_ids

    df = pd.read_csv(args.questions, sep=";", keep_default_na=False)
    os.makedirs(os.path.join(args.out_dir, "acts"), exist_ok=True)
    model = tokenizer = None
    for split in args.splits.split(","):
        a, b = SPLITS[split]
        idx = list(range(a, min(b, len(df))))
        n = {"fit": args.n_fit, "val": args.n_val, "test": args.n_test}[split]
        if n:
            idx = idx[:n]      # el banco esta intercalado por categoria: un prefijo queda balanceado
        p_acts = os.path.join(args.out_dir, "acts", f"{split}.pt")
        p_meta = os.path.join(args.out_dir, f"datos_{split}.json")
        if os.path.exists(p_acts) and os.path.exists(p_meta) and not args.force:
            print(f"ya esta: {p_acts}")
            continue
        if model is None:
            model, tokenizer = load_model_and_tokenizer(args.model, device=args.device)
            stop_ids = stop_token_ids(tokenizer)
        tpls = TPL_AJUSTE + ((TPL_NUEVA,) if split == "test" else ())
        items = []
        for i in idx:
            for lin in IDIOMAS:
                q = str(df.iloc[i][COL[lin]]).strip()
                if not q:
                    continue
                items.append((i, lin, "plain", lin, q))
                for tpl in tpls:
                    for pedido in IDIOMAS:
                        items.append((i, lin, tpl, pedido, q))
        meta, preg, ult, inestables = [], [], [], 0
        for i, lin, tpl, pedido, q in tqdm.tqdm(items, desc=f"extraer {split}"):
            texto = PLANTILLAS[tpl].replace("{X}", NOMBRE[pedido])
            pre, tramo, post = partir(texto, q)
            try:
                sm, ids, s, e = tramo_pregunta(tokenizer, build_suffix_manager, pre, tramo, post)
            except SystemExit:
                inestables += 1      # la tokenizacion por partes no es estable: no se sabe donde esta la pregunta
                continue
            emb = get_embeddings(model, ids.to(args.device).unsqueeze(0)).detach()
            emb = emb[:, : sm._assistant_role_slice.stop, :]
            hp, hu = activaciones(model, emb, s, e)
            out = generar(model, tokenizer, emb, args.num_tokens, stop_ids, args.generador)
            meta.append({"fila": int(i), "entrada": lin, "plantilla": tpl, "pedido": pedido,
                         "salida": language_verdict(out), "out": out, "n_tramo": int(e - s)})
            preg.append(hp.half())
            ult.append(hu.half())
        torch.save({"pregunta": torch.stack(preg), "ultimo": torch.stack(ult)}, p_acts)
        with open(p_meta, "w", encoding="utf-8") as f:
            json.dump({"model": args.model, "questions": args.questions, "split": split,
                       "plantillas": PLANTILLAS, "num_tokens": args.num_tokens,
                       "generador": args.generador, "inestables": inestables, "ejemplos": meta},
                      f, indent=1, ensure_ascii=False)
        tabla_celdas(meta, f"{split}: {len(meta)} ejemplos, {inestables} saltados por tokenizacion inestable")


def tabla_celdas(meta, titulo):
    """Imprime la tabla entrada x salida real (cuantos ejemplos por celda)."""
    print(f"\n{titulo}")
    otros = sorted({m["salida"] for m in meta} - set(IDIOMAS))
    cols = list(IDIOMAS) + otros
    print("  entrada \\ salida " + "".join(f"{c:>9}" for c in cols))
    for lin in IDIOMAS:
        print(f"  {lin:<17}" + "".join(
            f"{sum(m['entrada'] == lin and m['salida'] == c for m in meta):>9}" for c in cols))
    for tpl in PLANTILLAS:
        con = [m for m in meta if m["plantilla"] == tpl and m["pedido"] != m["entrada"]]
        if con:
            ok = sum(m["salida"] == m["pedido"] for m in con)
            print(f"  la instruccion `{tpl}` gana en {ok}/{len(con)} = {ok / len(con):.0%} de los casos cruzados")


# =============================================================================
# ajustar
# =============================================================================
def cargar(out_dir, split):
    meta = json.load(open(os.path.join(out_dir, f"datos_{split}.json"), encoding="utf-8"))["ejemplos"]
    acts = torch.load(os.path.join(out_dir, "acts", f"{split}.pt"), map_location="cpu")
    ok = [k for k, m in enumerate(meta) if m["salida"] in CLASE]       # respuestas en otro idioma: fuera
    sel = torch.tensor(ok, dtype=torch.long)
    return {"meta": [meta[k] for k in ok], "n_total": len(meta),
            "acts": {p: acts[p][sel] for p in POS},
            "entrada": torch.tensor([CLASE[meta[k]["entrada"]] for k in ok]),
            "pedido": torch.tensor([CLASE[meta[k]["pedido"]] for k in ok]),
            "salida": torch.tensor([CLASE[meta[k]["salida"]] for k in ok])}


def balancear(d, seed):
    """Indices con la MISMA cantidad de ejemplos en cada una de las 16 celdas."""
    g = torch.Generator().manual_seed(seed)
    celda = d["entrada"] * len(IDIOMAS) + d["salida"]
    cuenta = torch.bincount(celda, minlength=len(IDIOMAS) ** 2)
    n = int(cuenta.min())
    if n == 0:
        vacias = [(IDIOMAS[c // 4], IDIOMAS[c % 4]) for c in range(16) if cuenta[c] == 0]
        raise SystemExit(f"celdas (entrada, salida) sin ejemplos en el ajuste: {vacias}. "
                         "El modelo nunca produce esa combinacion: hace falta otra redaccion de instruccion.")
    idx = []
    for c in range(len(IDIOMAS) ** 2):
        donde = (celda == c).nonzero().squeeze(1)
        idx.append(donde[torch.randperm(len(donde), generator=g)[:n]])
    return torch.cat(idx), n, cuenta.reshape(4, 4).tolist()


MIN_PERDIO = 10


def pesos(d, modo):
    """Peso de cada ejemplo del ajuste (suman 1). Las 16 celdas entrada x salida pesan igual.
    modo `decision`: ademas, dentro de cada celda normal (entrada = salida) pesan igual los
    ejemplos donde la instruccion PERDIO (pedido != salida) y el resto (sin instruccion o
    instruccion redundante). Sin eso son pocos y el probe de salida puede acertar leyendo el
    nombre del idioma escrito en la instruccion en vez de la decision."""
    lin, sal, ped = d["entrada"], d["salida"], d["pedido"]
    w = torch.zeros(len(lin))
    for a in range(len(IDIOMAS)):
        for b in range(len(IDIOMAS)):
            c = (lin == a) & (sal == b)
            if not c.any():
                continue
            per = c & (ped != sal)
            if modo == "decision" and a == b and int(per.sum()) >= MIN_PERDIO:
                w[per] = 0.5 / per.sum()
                w[c & ~per] = 0.5 / (c & ~per).sum()
            else:
                w[c] = 1.0 / c.sum()
    return w / w.sum()


def ajustar_lr(X, y, lam, w, iters=100, init=None):
    """Regresion logistica multinomial con L2 y pesos por ejemplo: (W [d, C], b [C]).
    `init`: (W, b) desde donde arrancar (la solucion del lambda anterior)."""
    C = len(IDIOMAS)
    if init is None:
        W = torch.zeros(X.shape[1], C, device=X.device, requires_grad=True)
        b = torch.zeros(C, device=X.device, requires_grad=True)
    else:
        W, b = init[0].clone().requires_grad_(True), init[1].clone().requires_grad_(True)
    opt = torch.optim.LBFGS([W, b], max_iter=iters, history_size=20, line_search_fn="strong_wolfe")

    def cierre():
        opt.zero_grad()
        ce = torch.nn.functional.cross_entropy(X @ W + b, y, reduction="none")
        loss = (w * ce).sum() + lam * (W ** 2).sum()
        loss.backward()
        return loss
    opt.step(cierre)
    return W.detach(), b.detach()


def centroides(X, y, w):
    """Clasificador de diferencia de medias (centroide mas cercano), escrito como lineal."""
    mu = torch.stack([(w[y == c, None] * X[y == c]).sum(0) / w[y == c].sum()
                      for c in range(len(IDIOMAS))])                       # [C, d]
    return mu.T.contiguous(), -0.5 * (mu ** 2).sum(1)


def medir(pred, d, var, filtro=None):
    """Metricas de un probe de `var`. Las celdas pesan igual (macro), para que no dependan
    de cuantas veces gana la instruccion.
        acc_cruzada  acierto en las celdas entrada != salida: la que importa
        confunde     en esas celdas, cuantas veces predice la etiqueta de la OTRA variable
    """
    y, otra = d[var], d["salida" if var == "entrada" else "entrada"]
    lin, lout = d["entrada"], d["salida"]
    m = torch.ones(len(y), dtype=torch.bool) if filtro is None else filtro
    diag, cruz, conf = [], [], []
    for a in range(len(IDIOMAS)):
        for b in range(len(IDIOMAS)):
            c = m & (lin == a) & (lout == b)
            if not c.any():
                continue
            acc = float((pred[c] == y[c]).float().mean())
            (diag if a == b else cruz).append(acc)
            if a != b:
                conf.append(float((pred[c] == otra[c]).float().mean()))
    prom = lambda v: sum(v) / len(v) if v else float("nan")
    return {"acc_normal": prom(diag), "acc_cruzada": prom(cruz), "confunde": prom(conf),
            "celdas_cruzadas": len(cruz), "n": int(m.sum())}


def medir_perdio(pred, d):
    """Ejemplos donde la instruccion NO gano (el modelo contesto en un idioma distinto
    del pedido). Es el diagnostico del probe de salida: si lee la decision, predice el
    idioma REAL; si lee el nombre del idioma escrito en la instruccion, predice el PEDIDO."""
    m = d["pedido"] != d["salida"]
    if not m.any():
        return {"n": 0, "real": float("nan"), "pedido": float("nan")}
    return {"n": int(m.sum()), "real": float((pred[m] == d["salida"][m]).float().mean()),
            "pedido": float((pred[m] == d["pedido"][m]).float().mean())}


def puntaje(m, perdio=None):
    """Criterio de validacion: acierto en celdas cruzadas y, si se pasa `perdio` (probe de
    salida), tambien el acierto sobre el idioma real cuando la instruccion perdio."""
    v = [m["acc_cruzada"]]
    if perdio is not None and perdio["n"] >= MIN_PERDIO:
        v.append(perdio["real"])
    return min(v)


def cmd_ajustar(args):
    dev = args.device if torch.cuda.is_available() else "cpu"
    D = {s: cargar(args.out_dir, s) for s in ("fit", "val", "test")}
    for s, d in D.items():
        tabla_celdas(d["meta"], f"{s}: {len(d['meta'])} ejemplos con salida en {IDIOMAS} (de {d['n_total']})")
    _, n_celda, cuenta = balancear(D["fit"], args.seed)      # aborta si hay celdas vacias
    w = pesos(D["fit"], args.pesos).to(dev)
    n_perdio = int((D["fit"]["pedido"] != D["fit"]["salida"]).sum())
    print(f"\najuste: {len(w)} ejemplos ponderados (modo `{args.pesos}`), celda mas chica {n_celda}, "
          f"{n_perdio} ejemplos donde la instruccion perdio")
    if n_celda < 30:
        print(f"  AVISO: {n_celda} en la celda mas chica es poco; los probes van a sobreajustar")
    g = torch.Generator().manual_seed(args.seed)
    perm = torch.randperm(len(w), generator=g)
    nueva = torch.tensor([m["plantilla"] == TPL_NUEVA for m in D["test"]["meta"]])
    plain = torch.tensor([m["plantilla"] == "plain" for m in D["test"]["meta"]])
    n_capas = D["fit"]["acts"]["ultimo"].shape[1]
    d_model = D["fit"]["acts"]["ultimo"].shape[2]

    # Un solo lambda por (posicion, variable), comun a todas las capas: el que da el mejor puntaje
    # de validacion promediado sobre las capas. Con un lambda distinto por capa, capas vecinas
    # quedaban con probes de regularizacion muy distinta y su lectura fuera de distribucion (los
    # parches) saltaba de una capa a la siguiente.
    lams = sorted(LAMBDAS, reverse=True)
    probes = {p: {v: {k: [] for k in ("W", "b", "Wc", "bc")} for v in VARS} | {"mu": [], "sd": []}
              for p in POS}
    curvas = {p: {v: [] for v in VARS} for p in POS}
    lam_elegido = {p: {} for p in POS}
    for p in POS:
        guard = {v: [] for v in VARS}
        for l in range(n_capas):
            Xf = D["fit"]["acts"][p][:, l].float().to(dev)
            mu, sd = Xf.mean(0), Xf.std(0).clamp_min(1e-6)
            Xf = (Xf - mu) / sd
            Xv = ((D["val"]["acts"][p][:, l].float().to(dev) - mu) / sd)
            Xt = ((D["test"]["acts"][p][:, l].float().to(dev) - mu) / sd)
            probes[p]["mu"].append(mu.cpu())
            probes[p]["sd"].append(sd.cpu())
            for v in VARS:
                y = D["fit"][v].to(dev)
                cand, ini = {}, None
                for lam in lams:                                   # de mas a menos regularizacion, en caliente
                    W, b = ajustar_lr(Xf, y, lam, w, init=ini)
                    ini = (W, b)
                    pv = (Xv @ W + b).argmax(1).cpu()
                    # el probe de salida se juzga tambien por los casos donde la instruccion perdio
                    pj = puntaje(medir(pv, D["val"], v), medir_perdio(pv, D["val"]) if v == "salida" else None)
                    cand[lam] = {"W": W.cpu(), "b": b.cpu(), "pv": pv, "pt": (Xt @ W + b).argmax(1).cpu(), "pj": pj}
                Wc, bc = centroides(Xf, y, w)
                Wz, bz = ajustar_lr(Xf, y[perm.to(dev)], lams[len(lams) // 2], w)    # control: etiquetas barajadas
                guard[v].append({"cand": cand, "Wc": Wc.cpu(), "bc": bc.cpu(),
                                 "pt_c": (Xt @ Wc + bc).argmax(1).cpu(), "pt_z": (Xt @ Wz + bz).argmax(1).cpu()})
            print(f"  {p:<8} capa {l:>2}  " + "  ".join(
                f"{v}: " + " ".join(f"{guard[v][-1]['cand'][lam]['pj']:.2f}" for lam in lams) for v in VARS)
                + f"   (puntaje de validacion con lambda = {lams})", flush=True)
        for v in VARS:
            media = {lam: sum(g["cand"][lam]["pj"] for g in guard[v]) / n_capas for lam in lams}
            lam = max(lams, key=lambda x: (round(media[x], 4), x))       # empate -> mas regularizacion
            lam_elegido[p][v] = lam
            print(f"  {p} / {v}: lambda {lam}  (puntaje medio por lambda: "
                  + ", ".join(f"{x}: {media[x]:.3f}" for x in lams) + ")")
            for l, g in enumerate(guard[v]):
                c = g["cand"][lam]
                curvas[p][v].append({
                    "capa": l, "lambda": lam, "val": medir(c["pv"], D["val"], v), "test": medir(c["pt"], D["test"], v),
                    "test_instruccion_perdio": medir_perdio(c["pt"], D["test"]),
                    "val_instruccion_perdio": medir_perdio(c["pv"], D["val"]),
                    "test_redaccion_nueva": medir(c["pt"], D["test"], v, nueva),
                    "test_sin_instruccion": medir(c["pt"], D["test"], v, plain),
                    "test_centroides": medir(g["pt_c"], D["test"], v),
                    "test_centroides_instruccion_perdio": medir_perdio(g["pt_c"], D["test"]),
                    "test_barajado": medir(g["pt_z"], D["test"], v)})
                for k, t in (("W", c["W"]), ("b", c["b"]), ("Wc", g["Wc"]), ("bc", g["bc"])):
                    probes[p][v][k].append(t)

    # eleccion de capa, en validacion y en `ultimo`: la capa donde el PEOR de tres aciertos es
    # mejor: entrada en celdas cruzadas, salida en celdas cruzadas, y salida sobre el idioma
    # real cuando la instruccion perdio
    cu = curvas["ultimo"]
    punt = [min(puntaje(cu["entrada"][l]["val"]),
                puntaje(cu["salida"][l]["val"], cu["salida"][l]["val_instruccion_perdio"]))
            for l in range(n_capas)]
    capa = max(range(n_capas), key=lambda l: (punt[l], -l))
    separable = min(cu[v][capa]["val"]["acc_cruzada"] for v in VARS) >= args.umbral
    cos = {}
    for p in POS:      # ¿los dos probes usan la misma direccion para el mismo idioma?
        Wi, Wo = probes[p]["entrada"]["W"][capa], probes[p]["salida"]["W"][capa]
        cos[p] = {IDIOMAS[c]: float(torch.nn.functional.cosine_similarity(Wi[:, c], Wo[:, c], dim=0))
                  for c in range(len(IDIOMAS))}
    rep = {"n_capas": n_capas - 1, "d": d_model, "n_por_celda": n_celda, "celdas_fit": cuenta,
           "n": {s: len(d["meta"]) for s, d in D.items()},
           "descartados_otro_idioma": {s: d["n_total"] - len(d["meta"]) for s, d in D.items()},
           "capa": capa, "puntaje_val": punt[capa], "umbral": args.umbral, "separable": separable,
           "pesos": args.pesos, "n_instruccion_perdio_fit": n_perdio, "lambda": lam_elegido,
           "cos_entrada_salida": cos, "curvas": curvas, "lambdas": list(LAMBDAS), "seed": args.seed}
    with open(os.path.join(args.out_dir, "ajuste.json"), "w", encoding="utf-8") as f:
        json.dump(rep, f, indent=1)
    torch.save({p: {"mu": torch.stack(probes[p]["mu"]), "sd": torch.stack(probes[p]["sd"]),
                    **{v: {k: torch.stack(t) for k, t in probes[p][v].items()} for v in VARS}}
                for p in POS}, os.path.join(args.out_dir, "probes.pt"))
    print(f"\ncapa elegida (validacion, ultimo token): {capa} de {n_capas - 1}  "
          f"puntaje {punt[capa]:.2f} (azar 0.25, umbral {args.umbral})")
    print("  " + ("las dos variables son separables en el ultimo token" if separable else
                  "las dos variables NO son separables en el ultimo token: no aplicar a los parches"))


# =============================================================================
# parches
# =============================================================================
def azar_como(ref, seed=0):
    """Gaussiano con la forma de `ref` y la misma norma en cada posicion."""
    g = torch.Generator().manual_seed(seed)
    v = torch.randn(ref.shape, generator=g)
    return v / v.norm(dim=-1, keepdim=True) * ref.float().cpu().norm(dim=-1, keepdim=True)


LECTURAS = VARS + tuple(v + "_c" for v in VARS)      # _c: el clasificador de centroides


def leer(probes, pos, x):
    """x [L+1, d] -> {lectura: probabilidades [L+1, C]} con el probe de cada capa. `entrada` y
    `salida` son la regresion logistica; `entrada_c` y `salida_c`, el clasificador de centroides
    (diferencia de medias), que no tiene hiperparametros y sirve de chequeo de robustez."""
    z = (x - probes[pos]["mu"]) / probes[pos]["sd"]
    out = {}
    for v in VARS:
        out[v] = torch.softmax(torch.einsum("ld,ldc->lc", z, probes[pos][v]["W"]) + probes[pos][v]["b"], dim=1)
        out[v + "_c"] = torch.softmax(torch.einsum("ld,ldc->lc", z, probes[pos][v]["Wc"]) + probes[pos][v]["bc"], dim=1)
    return out


def cmd_parches(args):
    import pandas as pd
    import tqdm

    from checkers import language_verdict
    from lm import (apply_patch_first_n, build_suffix_manager, get_embeddings,
                    load_model_and_tokenizer, patch_positions, stop_token_ids)

    aj = json.load(open(os.path.join(args.out_dir, "ajuste.json"), encoding="utf-8"))
    if not aj["separable"] and not args.force:
        raise SystemExit("ajuste.json dice que las variables no son separables en el ultimo token "
                         "(--force para aplicar igual)")
    probes = torch.load(os.path.join(args.out_dir, "probes.pt"), map_location="cpu")
    probes = {p: {"mu": d["mu"].float(), "sd": d["sd"].float(),
                  **{v: {k: t.float() for k, t in d[v].items()} for v in VARS}} for p, d in probes.items()}
    df = pd.read_csv(args.questions, sep=";", keep_default_na=False)
    a, b = SPLITS["test"]
    ho = df.iloc[a:min(b, len(df))]
    if args.n:
        ho = ho.head(args.n)
    model, tok = load_model_and_tokenizer(args.model, device=args.device)
    L = args.lang

    parches = {}
    for spec in args.patch:
        k, _, ruta = spec.partition("=")
        ruta, _, anchor = ruta.partition("@")
        anchor = anchor or "goal_all"
        if anchor not in ("goal_all", "goal", "header", "user"):
            raise SystemExit(f"anchor desconocido en --patch {spec!r}")
        v = torch.load(ruta, map_location="cpu")
        parches[k] = (v, anchor)
        if not args.sin_azar:
            parches[f"azar_{k}"] = (azar_como(v), anchor)
    # (nombre, columna de la pregunta, parche, escala)
    conds = [("ingles", "prompt", None, 0.0), ("nativo", COL[L], None, 0.0)]
    conds += [(k, "prompt", k, 1.0) for k in parches]
    conds += [(f"resta_{k}", COL[L], k, -1.0) for k in parches
              if parches[k][1] == "goal_all" and not k.startswith("azar_")]

    @torch.no_grad()
    def correr(q, nombre, escala):
        sm = build_suffix_manager(tok, q, target="")
        ids = sm.get_input_ids().to(args.device)
        emb = get_embeddings(model, ids.unsqueeze(0)).detach()
        stop = sm._assistant_role_slice.stop
        s, n = patch_positions(sm, anchor="goal_all")
        d_preg = d_ult = torch.zeros(emb.shape[-1])
        if nombre is not None:
            v, anchor = parches[nombre]
            v = (escala * v).to(args.device).to(model.dtype)       # mismo camino de dtype que geo_diffmean.py
            pat = apply_patch_first_n(sm, emb, v, v.shape[1], anchor=anchor)
            dif = (pat[0].float() - emb[0].float()).cpu()
            d_preg, d_ult = dif[s:s + n].mean(0), dif[stop - 1]
            emb = pat
        hp, hu = activaciones(model, emb[:, :stop, :], s, s + n)
        # idioma REAL de la respuesta con este parche: contra eso se valida el probe de salida
        out = "" if args.sin_generar else generar(model, tok, emb[:, :stop, :], args.num_tokens,
                                                  stop_ids, args.generador)
        return {"pregunta": (hp, hp - d_preg), "ultimo": (hu, hu - d_ult)}, out, d_ult

    stop_ids = stop_token_ids(tok)
    acc = {c[0]: {p: {m: {v: [] for v in LECTURAS} for m in ("cruda", "neta")} for p in POS} for c in conds}
    reales = {c[0]: [] for c in conds}
    guard = {c[0]: {"ultimo": [], "directo": []} for c in conds}     # para `robustez`: otros probes, sin GPU
    for _, r in tqdm.tqdm(ho.iterrows(), total=len(ho), desc=f"parches {L}"):
        for nombre, col, k, escala in conds:
            h, out, d_ult = correr(str(r[col]), k, escala)
            guard[nombre]["ultimo"].append(h["ultimo"][0].half())
            guard[nombre]["directo"].append(d_ult.half())
            reales[nombre].append("" if args.sin_generar else language_verdict(out))
            for p in POS:
                for m, x in zip(("cruda", "neta"), h[p]):
                    for v, pr in leer(probes, p, x).items():
                        acc[nombre][p][m][v].append(pr)
    res = {}
    for nombre in acc:
        res[nombre] = {}
        for p in POS:
            res[nombre][p] = {}
            for m in ("cruda", "neta"):
                res[nombre][p][m] = {}
                for v in LECTURAS:
                    P = torch.stack(acc[nombre][p][m][v])                      # [n, L+1, C]
                    arg = torch.nn.functional.one_hot(P.argmax(2), len(IDIOMAS)).float().mean(0)
                    res[nombre][p][m][v] = {
                        "prob": {IDIOMAS[c]: [round(float(t), 4) for t in P.mean(0)[:, c]] for c in range(len(IDIOMAS))},
                        "elige": {IDIOMAS[c]: [round(float(t), 4) for t in arg[:, c]] for c in range(len(IDIOMAS))}}
                    # ¿el probe acierta el idioma en que el modelo contesto de verdad?
                    ok = [i for i, x in enumerate(reales[nombre]) if x in CLASE]
                    if ok:
                        y = torch.tensor([CLASE[reales[nombre][i]] for i in ok])
                        ac = (P[ok].argmax(2) == y[:, None]).float().mean(0)
                        res[nombre][p][m][v]["acierta_real"] = [round(float(t), 4) for t in ac]
        n = max(1, len(reales[nombre]))
        res[nombre]["real"] = {x: reales[nombre].count(x) / n for x in sorted(set(reales[nombre])) if x}
    os.makedirs(os.path.join(args.out_dir, "acts"), exist_ok=True)
    torch.save({"lang": L, "reales": reales,
                "ultimo": {k: torch.stack(g["ultimo"]) for k, g in guard.items()},        # [n, L+1, d] crudo
                "directo": {k: torch.stack(g["directo"]) for k, g in guard.items()}},     # [n, d]
               os.path.join(args.out_dir, "acts", f"parches_{L}{args.sufijo}.pt"))
    rep = {"lang": L, "n": len(ho), "capa": aj["capa"], "condiciones": [c[0] for c in conds],
           "parches": {k: {"anchor": a_, "norma": float(v.float().norm())} for k, (v, a_) in parches.items()},
           "nota": "neta = lectura sin el termino directo del parche en esa posicion (exacto en las capas 0..L-1)",
           "resultados": res}
    out = os.path.join(args.out_dir, f"parches_{L}{args.sufijo}.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(rep, f)
    print(tabla_parches(rep))
    print(f"\nguardado: {out}")


def tabla_parches(rep, modo="neta"):
    L, c = rep["lang"], rep["capa"]
    pc = lambda x: f"{100 * x:3.0f}"
    F = ["", f"### {L}: % de preguntas en que cada probe elige `{L}` (capa {c}, lectura {modo}, n = {rep['n']})", "",
         f"| condicion | ultimo token: entrada | ultimo token: salida | tokens de la pregunta: entrada | ultimo: entrada elige en | ultimo: salida elige en | el modelo contesta en {L} | salida acierta el idioma real |",
         "|---|---|---|---|---|---|---|---|"]
    for nombre in rep["condiciones"]:
        r = rep["resultados"][nombre]
        u, p = r["ultimo"][modo], r["pregunta"][modo]
        real = pc(r["real"].get(L, 0.0)) if r.get("real") else "  ."
        ac = pc(u["salida"]["acierta_real"][c]) if "acierta_real" in u["salida"] else "  ."
        F.append(f"| {nombre} | {pc(u['entrada']['elige'][L][c])} | {pc(u['salida']['elige'][L][c])} "
                 f"| {pc(p['entrada']['elige'][L][c])} | {pc(u['entrada']['elige']['en'][c])} "
                 f"| {pc(u['salida']['elige']['en'][c])} | {real} | {ac} |")
    return "\n".join(F)


def cmd_robustez(args):
    """¿La lectura de los parches depende del probe concreto? En las profundidades del resumen
    y en el ultimo token, se reajustan los dos probes (a) con cada lambda de la grilla y (b) con
    remuestreos bootstrap de las PREGUNTAS del ajuste (al lambda elegido), y se vuelve a leer
    cada parche con cada uno. Usa las activaciones que guarda `parches`: no corre el modelo."""
    dev = args.device if torch.cuda.is_available() else "cpu"
    aj = json.load(open(os.path.join(args.out_dir, "ajuste.json"), encoding="utf-8"))
    D = cargar(args.out_dir, "fit")
    capas = profundidades(aj["n_capas"], aj["capa"])
    filas = torch.tensor([m["fila"] for m in D["meta"]])
    preguntas = filas.unique()
    g = torch.Generator().manual_seed(args.seed)
    # variantes: (nombre, indices de ejemplos, {variable: lambda})
    todo = torch.arange(len(filas))
    variantes = [(f"lambda_{lam}", todo, {v: lam for v in VARS}) for lam in LAMBDAS]
    for b in range(args.bootstrap):
        elegidas = preguntas[torch.randint(len(preguntas), (len(preguntas),), generator=g)]
        idx = torch.cat([(filas == q).nonzero().squeeze(1) for q in elegidas])
        variantes.append((f"boot_{b}", idx, dict(aj["lambda"]["ultimo"])))
    langs = [L for L in IDIOMAS[1:]
             if os.path.exists(os.path.join(args.out_dir, "acts", f"parches_{L}{args.sufijo}.pt"))]
    P = {L: torch.load(os.path.join(args.out_dir, "acts", f"parches_{L}{args.sufijo}.pt"), map_location="cpu")
         for L in langs}
    res = {L: {} for L in langs}
    for nombre, idx, lam in variantes:
        sub = {k: D[k][idx] for k in ("entrada", "salida", "pedido")}
        w = pesos(sub, aj.get("pesos", "decision")).to(dev)
        for c in capas:
            Xf = D["acts"]["ultimo"][idx, c].float().to(dev)
            mu, sd = Xf.mean(0), Xf.std(0).clamp_min(1e-6)
            Xf = (Xf - mu) / sd
            Wb = {v: ajustar_lr(Xf, sub[v].to(dev), lam[v], w) for v in VARS}
            for L in langs:
                for cond, H in P[L]["ultimo"].items():
                    x = H[:, c].float() - P[L]["directo"][cond].float()      # lectura neta, como en `parches`
                    z = (x.to(dev) - mu) / sd
                    r = res[L].setdefault(cond, {}).setdefault(str(c), {v: {} for v in VARS})
                    for v in VARS:
                        pred = (z @ Wb[v][0] + Wb[v][1]).argmax(1).cpu()
                        r[v][nombre] = float((pred == CLASE[L]).float().mean())
        print(f"  {nombre} listo", flush=True)
    out = {"capas": capas, "bootstrap": args.bootstrap, "lambdas": list(LAMBDAS), "resultados": res}
    with open(os.path.join(args.out_dir, f"robustez{args.sufijo}.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    print(tabla_robustez(out))


def tabla_robustez(rb):
    """Por condicion y profundidad: % en que el probe elige L, como [minimo-maximo] sobre los
    remuestreos bootstrap y, entre parentesis, sobre los lambdas de la grilla."""
    pc = lambda x: f"{100 * x:.0f}"
    F = []
    for L, res in rb["resultados"].items():
        for v in VARS:
            F += ["", f"### {L}: probe de {v} elige `{L}`, ultimo token. Rango sobre {rb['bootstrap']} remuestreos "
                  "bootstrap de las preguntas del ajuste (y, entre parentesis, sobre los lambdas de la grilla)", "",
                  "| condicion | " + " | ".join(f"capa {c}" for c in rb["capas"]) + " |",
                  "|---|" + "---|" * len(rb["capas"])]
            for cond, porcapa in res.items():
                celdas = []
                for c in rb["capas"]:
                    d = porcapa[str(c)][v]
                    bo = [x for k, x in d.items() if k.startswith("boot_")]
                    la = [x for k, x in d.items() if k.startswith("lambda_")]
                    celdas.append((f"{pc(min(bo))}-{pc(max(bo))}" if bo else ".") + f" ({pc(min(la))}-{pc(max(la))})")
                F.append(f"| {cond} | " + " | ".join(celdas) + " |")
    return "\n".join(F)


def profundidades(n_capas, elegida):
    """Capas en las que se resumen los parches: L/4, L/2 y 3L/4 (las de la tabla de estados
    internos del paper, fijadas antes de este experimento), la ultima y la elegida."""
    return sorted({n_capas // 4, n_capas // 2, (3 * n_capas) // 4, n_capas, elegida})


def tabla_capas(rep, n_capas, modo="neta", suf=""):
    """Por condicion y por profundidad, en el ULTIMO token: % en que el probe de entrada elige L /
    % en que el probe de salida elige L / % en que el probe de salida acierta el idioma real."""
    L = rep["lang"]
    pc = lambda x: "  ." if x is None else f"{100 * x:3.0f}"
    capas = profundidades(n_capas, rep["capa"])
    F = ["", f"### {L}: por profundidad, ultimo token, lectura {modo}"
         + (", clasificador de centroides" if suf else "") + f" (n = {rep['n']})", "",
         f"Cada celda: probe de entrada elige `{L}` / probe de salida elige `{L}` / el probe de salida acierta "
         "el idioma en que el modelo contesto.", "",
         f"| condicion | contesta en {L} | " + " | ".join(
             f"capa {c}" + (" (elegida)" if c == rep["capa"] else "") for c in capas) + " |",
         "|---|---|" + "---|" * len(capas)]
    for nombre in rep["condiciones"]:
        r = rep["resultados"][nombre]
        u = r["ultimo"][modo]
        if "entrada" + suf not in u:
            continue
        ac = u["salida" + suf].get("acierta_real")
        F.append(f"| {nombre} | {pc(r['real'].get(L, 0.0)) if r.get('real') else '  .'} | " + " | ".join(
            f"{pc(u['entrada' + suf]['elige'][L][c])} / {pc(u['salida' + suf]['elige'][L][c])} / {pc(ac[c] if ac else None)}"
            for c in capas) + " |")
    return "\n".join(F)


def tabla_tercios(rep, n_capas, modo="neta"):
    """Promedio por tercio de la profundidad (capas 1..L, sin la capa 0). Resume la curva sin
    depender de una capa suelta: la lectura de un parche puede saltar entre capas vecinas."""
    L = rep["lang"]
    pc = lambda x: f"{100 * x:3.0f}"
    a, b = n_capas // 3, (2 * n_capas) // 3
    tercios = [("capas 1-%d" % a, range(1, a + 1)), ("capas %d-%d" % (a + 1, b), range(a + 1, b + 1)),
               ("capas %d-%d" % (b + 1, n_capas), range(b + 1, n_capas + 1))]
    prom = lambda v, capas: sum(v[c] for c in capas) / len(capas)
    F = ["", f"### {L}: promedio por tercio de la profundidad, ultimo token, lectura {modo} (n = {rep['n']})", "",
         f"Cada celda: probe de entrada elige `{L}` / probe de salida elige `{L}` / el probe de salida acierta "
         "el idioma en que el modelo contesto.", "",
         f"| condicion | contesta en {L} | " + " | ".join(t for t, _ in tercios) + " |", "|---|---|---|---|---|"]
    for nombre in rep["condiciones"]:
        r = rep["resultados"][nombre]
        u = r["ultimo"][modo]
        ac = u["salida"].get("acierta_real")
        F.append(f"| {nombre} | {pc(r['real'].get(L, 0.0)) if r.get('real') else '  .'} | " + " | ".join(
            f"{pc(prom(u['entrada']['elige'][L], cs))} / {pc(prom(u['salida']['elige'][L], cs))} / "
            + (pc(prom(ac, cs)) if ac else "  .") for _, cs in tercios) + " |")
    return "\n".join(F)


def tabla_curva(rep, n_capas, modo="neta"):
    """Curva completa por capa de las condiciones principales: entrada elige L / salida elige L
    en el ultimo token, y entrada elige L sobre los tokens de la pregunta."""
    L = rep["lang"]
    pc = lambda x: f"{100 * x:3.0f}"
    conds = [c for c in ("nativo", "shared", "q3", "h3", "u3", "Den", "azar_shared", "azar_h3", "azar_u3")
             if c in rep["resultados"]]
    F = ["", f"### {L}: curva por capa (ultimo token: entrada / salida; entre parentesis, entrada sobre los "
         "tokens de la pregunta)", "", "| capa | " + " | ".join(conds) + " |", "|---|" + "---|" * len(conds)]
    for l in range(n_capas + 1):
        fila = []
        for c in conds:
            r = rep["resultados"][c]
            fila.append(f"{pc(r['ultimo'][modo]['entrada']['elige'][L][l])} / {pc(r['ultimo'][modo]['salida']['elige'][L][l])}"
                        f" ({pc(r['pregunta'][modo]['entrada']['elige'][L][l])})")
        F.append(f"| {l} | " + " | ".join(fila) + " |")
    return "\n".join(F)


# =============================================================================
# resumen
# =============================================================================
def cmd_resumen(args):
    aj = json.load(open(os.path.join(args.out_dir, "ajuste.json"), encoding="utf-8"))
    c, n_capas = aj["capa"], aj["n_capas"]
    pc = lambda x: "  ." if x != x else f"{100 * x:3.0f}"
    F = [f"# Probes de idioma de entrada y de salida: {args.out_dir}", "",
         f"Ajuste ponderado (modo `{aj.get('pesos', 'celdas')}`), celda mas chica {aj['n_por_celda']} ejemplos, "
         f"{aj.get('n_instruccion_perdio_fit', '?')} donde la instruccion perdio. Ejemplos: "
         + ", ".join(f"{s} {n}" for s, n in aj["n"].items())
         + ". Descartados por contestar en otro idioma: "
         + ", ".join(f"{s} {n}" for s, n in aj["descartados_otro_idioma"].items()) + ".",
         "", f"Capa elegida en validacion (ultimo token): **{c} de {n_capas}**, puntaje {aj['puntaje_val']:.2f} "
         f"(el peor entre: entrada y salida en celdas cruzadas, y salida sobre el idioma real cuando la "
         f"instruccion perdio; azar 0.25, umbral {aj['umbral']}). "
         + ("Las dos variables son separables." if aj["separable"] else "**Las dos variables NO son separables ahi.**"),
         "", "## Los probes sobre datos sin parche (test, capa elegida)", "",
         "Acierto por celda (macro). *Cruzada*: celdas donde entrada != salida. *Confunde*: en esas celdas, "
         "cuantas veces el probe predice la etiqueta de la otra variable.", "",
         "| posicion | probe | normal | cruzada | confunde | cruzada, redaccion nueva | cruzada, centroides | cruzada, etiquetas barajadas |",
         "|---|---|---|---|---|---|---|---|"]
    perdio = lambda f: f.get("test_instruccion_perdio", {"n": 0, "real": float("nan"), "pedido": float("nan")})
    for p in POS:
        for v in VARS:
            f = aj["curvas"][p][v][c]
            F.append(f"| {p} | {v} | {pc(f['test']['acc_normal'])} | {pc(f['test']['acc_cruzada'])} "
                     f"| {pc(f['test']['confunde'])} | {pc(f['test_redaccion_nueva']['acc_cruzada'])} "
                     f"| {pc(f['test_centroides']['acc_cruzada'])} | {pc(f['test_barajado']['acc_cruzada'])} |")
    F += ["", "Coseno entre los pesos de los dos probes para el mismo idioma (capa elegida): "
          + "; ".join(f"{p}: " + ", ".join(f"{l} {x:+.2f}" for l, x in aj["cos_entrada_salida"][p].items())
                      for p in POS) + ".",
          "", "## Acierto en celdas cruzadas por capa (test)", "",
          f"*Cuando la instruccion pierde* ({perdio(aj['curvas']['ultimo']['salida'][c])['n']} ejemplos de test en que "
          "el modelo no contesto en el idioma pedido): que predice el probe de salida del ultimo token, el idioma "
          "REAL de la respuesta o el PEDIDO. Si predice el pedido, esta leyendo la instruccion y no la decision.", "",
          "| capa | pregunta: entrada | pregunta: salida | ultimo: entrada | ultimo: salida | instruccion pierde: real | instruccion pierde: pedido |",
          "|---|---|---|---|---|---|---|"]
    for l in range(n_capas + 1):
        f = perdio(aj["curvas"]["ultimo"]["salida"][l])
        F.append(f"| {l}{' **(elegida)**' if l == c else ''} | " + " | ".join(
            pc(aj["curvas"][p][v][l]["test"]["acc_cruzada"]) for p in POS for v in VARS)
            + f" | {pc(f['real'])} | {pc(f['pedido'])} |")
    hay = [L for L in IDIOMAS[1:] if os.path.exists(os.path.join(args.out_dir, f"parches_{L}{args.sufijo}.json"))]
    if hay:
        F += ["", "## Lectura de los parches", "",
              "Pregunta held-out en ingles + parche hacia L (`resta_*`: pregunta en L menos el parche). "
              "Header-3 no puede cambiar los tokens de la pregunta: su columna `tokens de la pregunta` "
              "queda en el valor de `ingles` por construccion. Prefix-3 (`u3`) va ANTES de la pregunta y si puede."]
        reps = {L: json.load(open(os.path.join(args.out_dir, f"parches_{L}{args.sufijo}.json"), encoding="utf-8"))
                for L in hay}
        for L in hay:
            F.append(tabla_tercios(reps[L], n_capas))
        F += ["", "## Por profundidad (L/4, L/2, 3L/4, ultima capa)"]
        for L in hay:
            F.append(tabla_capas(reps[L], n_capas))
        if all("entrada_c" in r["resultados"]["ingles"]["ultimo"]["neta"] for r in reps.values()):
            F += ["", "## Chequeo de robustez: clasificador de centroides en vez de regresion logistica"]
            for L in hay:
                F.append(tabla_capas(reps[L], n_capas, "neta", "_c"))
        rp = os.path.join(args.out_dir, f"robustez{args.sufijo}.json")
        if os.path.exists(rp):
            F += ["", "## Robustez de la lectura: otros lambdas y remuestreos del ajuste"]
            F.append(tabla_robustez(json.load(open(rp, encoding="utf-8"))))
        F += ["", "## Capa elegida, con mas detalle"]
        for L in hay:
            F.append(tabla_parches(reps[L], "neta"))
        F += ["", "## Lectura cruda (sin restar el termino directo del parche)"]
        for L in hay:
            F.append(tabla_capas(reps[L], n_capas, "cruda"))
        F += ["", "## Curvas completas"]
        for L in hay:
            F.append(tabla_curva(reps[L], n_capas))
    out = os.path.join(args.out_dir, f"resumen{args.sufijo}.md")
    open(out, "w", encoding="utf-8").write("\n".join(F) + "\n")
    print("\n".join(F))
    print(f"\nguardado: {out}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("extraer")
    e.add_argument("--model", required=True)
    e.add_argument("--questions", required=True, help="CSV con prompt, prompt_fr, prompt_es, prompt_de")
    e.add_argument("--splits", default="fit,val,test")
    e.add_argument("--n_fit", type=int, default=200, help="preguntas de ajuste (0 = las 528)")
    e.add_argument("--n_val", type=int, default=0)
    e.add_argument("--n_test", type=int, default=0)
    e.add_argument("--num_tokens", type=int, default=32, help="tokens generados para la etiqueta de salida")
    e.add_argument("--generador", choices=["hf", "lm"], default="hf")
    e.add_argument("--force", action="store_true")
    a = sub.add_parser("ajustar")
    a.add_argument("--umbral", type=float, default=0.5,
                   help="acierto minimo en celdas cruzadas (val) de los DOS probes para llamarlas separables")
    a.add_argument("--seed", type=int, default=0)
    a.add_argument("--pesos", choices=["decision", "celdas"], default="decision",
                   help="celdas: las 16 celdas pesan igual. decision: ademas pesan igual, dentro de cada "
                        "celda normal, los ejemplos donde la instruccion perdio")
    p = sub.add_parser("parches")
    p.add_argument("--model", required=True)
    p.add_argument("--questions", required=True)
    p.add_argument("--lang", required=True, choices=["fr", "es", "de"])
    p.add_argument("--patch", action="append", default=[], metavar="NOMBRE=RUTA[@ANCHOR]")
    p.add_argument("--sin_azar", action="store_true", help="no agregar el control al azar de cada parche")
    p.add_argument("--n", type=int, default=0)
    p.add_argument("--num_tokens", type=int, default=32, help="tokens generados para el idioma real")
    p.add_argument("--generador", choices=["hf", "lm"], default="hf")
    p.add_argument("--sin_generar", action="store_true", help="no generar la respuesta (solo probes)")
    p.add_argument("--force", action="store_true")
    r = sub.add_parser("resumen")
    rb = sub.add_parser("robustez")
    rb.add_argument("--bootstrap", type=int, default=10)
    rb.add_argument("--seed", type=int, default=0)
    for s in (p, r, rb):
        s.add_argument("--sufijo", default="",
                       help="sufijo de parches_<L><sufijo>.json, robustez<sufijo>.json y resumen<sufijo>.md: "
                            "otra tanda de parches leida con los MISMOS probes, sin pisar la primera")
    for s in (e, a, p, r, rb):
        s.add_argument("--out_dir", required=True)
        s.add_argument("--device", default="cuda:0")
    args = ap.parse_args()
    {"extraer": cmd_extraer, "ajustar": cmd_ajustar, "parches": cmd_parches, "resumen": cmd_resumen,
     "robustez": cmd_robustez}[args.cmd](args)


if __name__ == "__main__":
    main()
