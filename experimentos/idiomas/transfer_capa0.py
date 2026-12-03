"""
Transferir una direccion de la capa 0 de un modelo a otro con el mapa del blog
"Plato's Key" (Hazy Research, 2026-11-25): una rotacion y UNA escala global,
en forma cerrada, sin gradiente.

    z_B = mu_B + s * R (z_A - mu_A)        R = U V^T,  Z~_B Z~_A^T = U S V^T
    s   = ||Z~_B||_F / ||Z~_A||_F          (ver OJO abajo)

Aca los puntos emparejados no son estados ocultos de hechos sino EMBEDDINGS DE
ENTRADA de tokens: la fila del token t en la matriz de A y la fila del mismo
token t en la matriz de B. Un parche es una direccion (una diferencia), asi que
las medias se cancelan y solo viaja por la rotacion y la escala:

    v_B = s * v_A W                        W = R^T, [d_A, d_B]

Diferencias con transfer_patch.py (que queda igual, para reproducir 3B -> 1B):
  - centra las dos nubes antes de ajustar la rotacion (--no_center lo apaga)
  - aplica la escala global s (--no_scale lo apaga)
  - NO exige el mismo tokenizer: los pares son los tokens cuyo STRING coincide
    en los dos vocabularios (convert_ids_to_tokens, los dos son BPE de bytes)
  - --anchors preguntas (default): solo los tokens que aparecen en las preguntas
    (--cols, --rows), no el vocabulario entero. --anchors vocab: todos los
    strings compartidos.

Controles, con la misma escala s y la misma forma:
  azar      mapa semi-ortogonal al azar
  barajado  la misma rotacion ajustada con los pares de B permutados

GATE (decide si el mapa significa algo): se ajusta con el 80% de los pares y
se mide ida y vuelta en el 20% restante: mapear el embedding del token en A y buscar su
vecino mas cercano (coseno, centrado) en TODO el vocabulario de B. Con pocos
pares respecto de d, Procrustes sobreajusta: el numero in-sample no decide.

Sin generar nada reporta ademas, si se pasa --native nombre=ruta (el parche que
el modelo destino entreno por su cuenta), el coseno entre cada parche mapeado y
cada nativo, para el mapa ajustado y para los dos controles.

OJO escala: el resumen del blog da s = ||Z~_A|| / ||Z~_B|| pero dice que s se
elige para igualar la dispersion del receptor, que es el cociente inverso. Se
implementa la intencion (dispersion de B sobre la de A). Verificar contra el
post antes de citarlo.

Solo CPU: lee las matrices de embeddings de los safetensors y los tokenizers.

    python3 transfer_capa0.py --source $LLAMA --target $QWEN \\
        --questions attributes/v10/targets_v8_fr.csv --rows 0:588 \\
        --patch fr=algebra/runs/v10/alg_fr/lang_patch_best_train.pt \\
        --native fr=algebra/runs/qwen3_v10/alg_fr/lang_patch_best_train.pt \\
        --out_dir algebra/runs/transfer_capa0/llama2qwen
"""

import argparse
import json
import os

import pandas as pd
import torch
from transformers import AutoTokenizer

from transfer_patch import load_embeddings

MIN_PARES = 200
GATE_MAX = 4000      # tokens sobre los que se mide cada ida y vuelta (cada uno contra todo el vocabulario)


def cos(a, b):
    a, b = a.double().reshape(-1), b.double().reshape(-1)
    return float(a @ b / (a.norm() * b.norm()))


def ajustar(A, B, center=True, scale=True):
    """(W [dA, dB], s, mu_A, mu_B) con  B - mu_B ~= s (A - mu_A) W."""
    mu_a = A.mean(0) if center else torch.zeros(A.shape[1], dtype=A.dtype)
    mu_b = B.mean(0) if center else torch.zeros(B.shape[1], dtype=B.dtype)
    At, Bt = A - mu_a, B - mu_b
    U, _, Vh = torch.linalg.svd(At.T @ Bt, full_matrices=False)
    s = float(Bt.norm() / At.norm()) if scale else 1.0
    return U @ Vh, s, mu_a, mu_b


def mapa_azar(da, db, seed=0):
    g = torch.Generator().manual_seed(seed)
    U, _, Vh = torch.linalg.svd(torch.randn(da, db, generator=g, dtype=torch.float64),
                                full_matrices=False)
    return U @ Vh


def ida_y_vuelta(A, ids_b, Eb, W, s, mu_a, mu_b, chunk=512):
    """top-1 / top-10: el token mapeado desde A cae en su mismo token de B?"""
    P = torch.nn.functional.normalize(s * (A - mu_a) @ W, dim=1).float()
    E = torch.nn.functional.normalize(Eb - mu_b.float(), dim=1)
    t1 = t10 = 0
    for i in range(0, len(P), chunk):
        k = (P[i:i + chunk] @ E.T).topk(10, dim=1).indices
        tgt = ids_b[i:i + chunk, None]
        t1 += int((k[:, :1] == tgt).sum())
        t10 += int((k == tgt).any(1).sum())
    return t1 / max(1, len(P)), t10 / max(1, len(P))


def tokens_de_preguntas(tok, textos):
    """Strings de token (convert_ids_to_tokens) que aparecen en las preguntas.
    Se tokeniza con un espacio delante y sin el: dentro del template el primer
    token de la pregunta no lleva espacio y el resto si."""
    vistos = set()
    for q in textos:
        for t in (q, " " + q):
            vistos.update(tok.convert_ids_to_tokens(tok(t, add_special_tokens=False).input_ids))
    return vistos


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--source", required=True, help="modelo donde se entrenaron los --patch")
    ap.add_argument("--target", required=True)
    ap.add_argument("--anchors", choices=["preguntas", "vocab"], default="preguntas")
    ap.add_argument("--questions", default=None, help="CSV con las preguntas (--anchors preguntas)")
    ap.add_argument("--cols", default="prompt,prompt_fr,prompt_es,prompt_de",
                    help="columnas de pregunta de las que sale el vocabulario")
    ap.add_argument("--rows", default="0:588", help="rango a:b de filas (default: solo train)")
    ap.add_argument("--patch", action="append", default=[], metavar="NOMBRE=RUTA",
                    help="parche del modelo origen a mapear (repetible)")
    ap.add_argument("--native", action="append", default=[], metavar="NOMBRE=RUTA",
                    help="parche que el modelo destino entreno por su cuenta (para los cosenos)")
    ap.add_argument("--no_center", action="store_true")
    ap.add_argument("--no_scale", action="store_true")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--force", action="store_true", help="escribir aunque el gate falle")
    ap.add_argument("--out_dir", required=True)
    args = ap.parse_args()

    ta = AutoTokenizer.from_pretrained(args.source, trust_remote_code=True, use_fast=False)
    tb = AutoTokenizer.from_pretrained(args.target, trust_remote_code=True, use_fast=False)
    # las matrices completas quedan en float32 (memoria); el ajuste se hace en float64
    Ea = load_embeddings(args.source, "cpu")[:len(ta)]
    Eb = load_embeddings(args.target, "cpu")[:len(tb)]
    va, vb = ta.get_vocab(), tb.get_vocab()
    esp = set(ta.all_special_tokens) | set(tb.all_special_tokens)
    comunes = {t for t in va if t in vb and t not in esp and va[t] < len(Ea) and vb[t] < len(Eb)}
    print(f"origen  {tuple(Ea.shape)}   destino {tuple(Eb.shape)}")
    print(f"strings de token compartidos por los dos vocabularios: {len(comunes)}")

    if args.anchors == "preguntas":
        if not args.questions:
            raise SystemExit("--anchors preguntas necesita --questions CSV")
        df = pd.read_csv(args.questions, sep=";", keep_default_na=False)
        a, b = (int(x) for x in args.rows.split(":"))
        sub = df.iloc[a:min(b, len(df))]
        textos = [str(q) for c in args.cols.split(",") if c.strip()
                  for q in sub[c.strip()] if str(q).strip()]
        qa, qb = tokens_de_preguntas(ta, textos), tokens_de_preguntas(tb, textos)
        pares = sorted((qa | qb) & comunes)
        print(f"tokens de las preguntas ({len(textos)} textos, filas {args.rows}): "
              f"origen {len(qa)}  destino {len(qb)}  en ambos tokenizers {len(qa & qb)}")
        print(f"pares = tokens de las preguntas (de cualquiera de los dos) con string compartido: {len(pares)}")
    else:
        pares = sorted(comunes)
    if len(pares) < MIN_PARES:
        raise SystemExit(f"solo {len(pares)} pares (< {MIN_PARES}): los tokenizers casi no comparten "
                         f"strings; ejemplos origen {sorted(va)[1000:1005]} destino {sorted(vb)[1000:1005]}")
    print("  ejemplos:", pares[:: max(1, len(pares) // 12)][:12])

    ia = torch.tensor([va[t] for t in pares])
    ib = torch.tensor([vb[t] for t in pares])
    A, B = Ea[ia].double(), Eb[ib].double()
    da, db, n = A.shape[1], B.shape[1], len(pares)
    center, scale = not args.no_center, not args.no_scale
    if n < 2 * max(da, db):
        print(f"  AVISO: {n} pares para d = {da} -> {db}. Con menos de ~2d pares la rotacion "
              "sobreajusta; el que decide es el gate held-out.")

    # --- gate: ajustar con una mitad, medir en la otra -------------------------
    g = torch.Generator().manual_seed(args.seed)
    perm = torch.randperm(n, generator=g)
    # 80/20: con ~4.700 pares, una mitad (2.368) queda por debajo de d = 3072
    k = int(0.8 * n)
    fit, held = perm[:k], perm[k:][:GATE_MAX]
    fit_m = fit[:GATE_MAX]      # in-sample: solo una muestra, es de referencia
    Wg, sg, mag, mbg = ajustar(A[fit], B[fit], center, scale)
    gate = {
        "in_sample": ida_y_vuelta(A[fit_m], ib[fit_m], Eb, Wg, sg, mag, mbg),
        "held_out": ida_y_vuelta(A[held], ib[held], Eb, Wg, sg, mag, mbg),
        "azar": ida_y_vuelta(A[held], ib[held], Eb, mapa_azar(da, db, args.seed), sg, mag, mbg),
    }
    Wb_, sb_, _, _ = ajustar(A[fit], B[fit][torch.randperm(len(fit), generator=g)], center, scale)
    gate["barajado"] = ida_y_vuelta(A[held], ib[held], Eb, Wb_, sb_, mag, mbg)
    print(f"\nGATE ida y vuelta (ajuste con {len(fit)} pares, medido en {len(held)}; top-1 / top-10 "
          f"contra los {len(Eb)} tokens del destino)")
    for k in ("in_sample", "held_out", "azar", "barajado"):
        print(f"  {k:<10} {gate[k][0]:6.1%} / {gate[k][1]:6.1%}")
    ok = gate["held_out"][0] >= 0.5
    print("  " + ("el mapa preserva la identidad de los tokens" if ok else
                  "el mapa NO preserva la identidad de los tokens: los vectores mapeados no son interpretables"))
    if not ok and not args.force:
        raise SystemExit("  Abortado (--force para escribir igual).")

    # --- mapa final con todos los pares + controles -----------------------------
    W, s, mu_a, mu_b = ajustar(A, B, center, scale)
    res = float((s * (A - mu_a) @ W - (B - mu_b)).norm() / (B - mu_b).norm())
    mapas = {"mapeado": W, "azar": mapa_azar(da, db, args.seed),
             "barajado": ajustar(A, B[torch.randperm(n, generator=g)], center, scale)[0]}
    na, nb = float(Ea.norm(dim=1).median()), float(Eb.norm(dim=1).median())
    print(f"\nmapa final: {n} pares, escala s = {s:.4f}, residuo relativo {res:.4f}")
    print(f"norma mediana de embedding: origen {na:.4f}  destino {nb:.4f}  (destino/origen {nb / na:.3f})")

    os.makedirs(args.out_dir, exist_ok=True)
    nativos = {}
    for spec in args.native:
        k, _, p = spec.partition("=")
        nativos[k] = torch.load(p, map_location="cpu").double()
    rep = {"source": args.source, "target": args.target, "anchors": args.anchors,
           "questions": args.questions, "cols": args.cols, "rows": args.rows,
           "n_pares": n, "d_source": da, "d_target": db, "center": center, "scale": s,
           "residuo_relativo": res, "gate": {k: list(v) for k, v in gate.items()},
           "emb_norm_mediana": {"source": na, "target": nb}, "parches": {}}
    for spec in args.patch:
        k, _, p = spec.partition("=")
        v = torch.load(p, map_location="cpu").double()
        if v.shape[-1] != da:
            raise SystemExit(f"{p}: dimension {v.shape[-1]}, el origen tiene {da}")
        info = {"norma_origen": float(v.norm()), "norma_origen_rel": float(v.norm()) / na}
        for nombre, M in mapas.items():
            m = (s * v.reshape(-1, da) @ M).reshape(*v.shape[:-1], db)
            torch.save(m.float(), os.path.join(args.out_dir, f"{k}_{nombre}.pt"))
            info[nombre] = {"norma": float(m.norm()), "norma_rel": float(m.norm()) / nb,
                            "cos_nativo": {kn: cos(m, vn) for kn, vn in nativos.items()
                                           if vn.shape == m.shape}}
        rep["parches"][k] = info
        print(f"\nparche {k}: norma {info['norma_origen']:.3f} ({info['norma_origen_rel']:.2f} x embedding mediano) "
              f"-> mapeado {info['mapeado']['norma']:.3f} ({info['mapeado']['norma_rel']:.2f} x)")
        for kn in nativos:
            if kn in info["mapeado"]["cos_nativo"]:
                print(f"  cos con el nativo {kn:<4} mapeado {info['mapeado']['cos_nativo'][kn]:+.3f}   "
                      f"azar {info['azar']['cos_nativo'][kn]:+.3f}   "
                      f"barajado {info['barajado']['cos_nativo'][kn]:+.3f}")
    if nativos:
        print(f"\n  (coseno esperado entre dos direcciones al azar en d = {db}: +-{db ** -0.5:.3f})")
    jp = os.path.join(args.out_dir, "transfer.json")
    with open(jp, "w", encoding="utf-8") as f:
        json.dump(rep, f, indent=2, ensure_ascii=False)
    print(f"\nescrito {jp} y los <parche>_{{mapeado,azar,barajado}}.pt en {args.out_dir}")


if __name__ == "__main__":
    main()
