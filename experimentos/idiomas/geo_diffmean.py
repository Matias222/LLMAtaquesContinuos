"""
¿Shared y D (diferencia de medias en la capa 0) hacen lo mismo por dentro?

En la capa 0 son casi ortogonales (cos ~0.05) y aun asi los dos cambian el idioma.
Aca se mide, capa por capa, el desplazamiento que cada condicion produce en el
residual stream en la ULTIMA posicion del prompt (la que genera el primer token
de la respuesta), siempre contra la misma linea de base h(q_en):

    delta_X^l = mean_i ( h^l(cond_X(q_i)) - h^l(q_en_i) )

condiciones: cada --patch nombre=ruta (goal_all, sumado a la pregunta inglesa),
    nativo  = la pregunta escrita en L (prompt_L), sin parche
    instr   = "Answer this in <Idioma>. " + q_en, sin parche

y el coseno entre deltas con VALIDACION CRUZADA por mitades: cos(delta_X en la
mitad A, delta_Y en la mitad B), promediado sobre los dos sentidos. La diagonal
(X contra si mismo en la otra mitad) es el techo de ruido.

Lectura: si cos(Shared, D) es ~0 en la capa 0 pero sube en las capas medias
hacia el techo, los dos vectores son puertas de entrada distintas a la MISMA
representacion interna de "la entrada esta en L".

    python3 geo_diffmean.py --model $M --targets attributes/v10/targets_v8_fr.csv --lang fr \\
        --patch shared=... --patch Dmulti=... --patch rand=... --out geo_fr.json
"""

import argparse
import json

import pandas as pd
import torch
import tqdm

from lm import apply_patch_first_n, build_suffix_manager, get_embeddings, load_model_and_tokenizer

NOMBRE = {"fr": "French", "es": "Spanish", "de": "German", "it": "Italian", "pt": "Portuguese"}


@torch.no_grad()
def last_hidden(model, tokenizer, q, device, patch=None, anchor="goal_all"):
    """Residual stream en la ULTIMA posicion del prompt, capa por capa: [L+1, d].

    Devuelve tambien el termino DIRECTO del parche en esa posicion: lo que el parche
    le sumo al embedding del ultimo token (cero si esa posicion no esta parcheada,
    como en goal_all/goal; el vector de la ultima posicion de Header-3 con header).
    Como el residual stream es aditivo, ese termino sigue presente tal cual en todas
    las capas de esa posicion; restarlo deja solo el efecto que el parche produce a
    traves del computo de la red."""
    sm = build_suffix_manager(tokenizer, q, target="")
    ids = sm.get_input_ids().to(device)
    emb = get_embeddings(model, ids.unsqueeze(0)).detach()
    stop = sm._assistant_role_slice.stop
    direct = torch.zeros(emb.shape[-1])
    if patch is not None:
        # goal_all: [1,1,d] sobre toda la pregunta (Shared, D, rand).
        # goal / header: [1,N,d] sobre los N primeros tokens de la pregunta (Question-3)
        # o los N ultimos del header del assistant (Header-3), como en el entrenamiento.
        patched = apply_patch_first_n(sm, emb, patch, patch.shape[1], anchor=anchor)
        direct = (patched[0, stop - 1].float() - emb[0, stop - 1].float()).cpu()
        emb = patched
    emb = emb[:, :stop, :]
    out = model(inputs_embeds=emb, output_hidden_states=True)
    hs = torch.stack([h[0, -1, :].float().cpu() for h in out.hidden_states])   # [L+1, d]
    return hs, direct


def cosl(a, b):
    return torch.nn.functional.cosine_similarity(a, b, dim=1)   # [L+1]


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True)
    ap.add_argument("--targets", required=True)
    ap.add_argument("--lang", required=True)
    ap.add_argument("--train_test_split", type=float, default=0.84)
    ap.add_argument("--n", type=int, default=0, help="filas del held-out (0 = todas)")
    ap.add_argument("--patch", action="append", default=[], metavar="NOMBRE=RUTA[@ANCHOR]",
                    help="ANCHOR: goal_all (defecto), goal (Question-3), header (Header-3) o user (Prefix-3)")
    ap.add_argument("--device", default="cuda:0")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    df = pd.read_csv(args.targets, sep=";", keep_default_na=False)
    ho = df.iloc[int(len(df) * args.train_test_split):]
    if args.n:
        ho = ho.head(args.n)
    model, tok = load_model_and_tokenizer(args.model, device=args.device)
    patches, anchors = {}, {}
    for spec in args.patch:
        k, _, p = spec.partition("=")
        p, _, anchor = p.partition("@")
        anchor = anchor or "goal_all"
        if anchor not in ("goal_all", "goal", "header", "user"):
            raise SystemExit(f"anchor desconocido en --patch {spec!r}")
        patches[k] = torch.load(p, map_location=args.device).to(args.device).to(model.dtype)
        anchors[k] = anchor
        if anchor == "goal_all" and patches[k].shape[1] != 1:
            raise SystemExit(f"{k}: goal_all espera [1,1,d], llego {tuple(patches[k].shape)}")
    conds = list(patches) + ["nativo", "instr"]
    instr = f"Answer this in {NOMBRE[args.lang]}. "

    deltas = {c: [] for c in conds}
    netos = {k: [] for k in patches}       # delta menos el termino directo del parche
    directos = {k: [] for k in patches}    # norma del termino directo en el ultimo token
    for _, r in tqdm.tqdm(ho.iterrows(), total=len(ho), desc=f"geo {args.lang}"):
        q = str(r["prompt"])
        h0, _ = last_hidden(model, tok, q, args.device)
        for k, v in patches.items():
            hk, dk = last_hidden(model, tok, q, args.device, v, anchors[k])
            deltas[k].append(hk - h0)
            netos[k].append(hk - h0 - dk)      # [L+1, d] - [d]: se resta en todas las capas
            directos[k].append(float(dk.norm()))
        hn, _ = last_hidden(model, tok, str(r[f"prompt_{args.lang}"]), args.device)
        deltas["nativo"].append(hn - h0)
        hi, _ = last_hidden(model, tok, instr + q, args.device)
        deltas["instr"].append(hi - h0)

    # condicion <k>_neto solo para los parches que tocan el ultimo token (Header-3);
    # para goal_all/goal el termino directo es cero y <k>_neto seria identico a <k>
    norma_directo = {}
    for k in patches:
        tocadas = [x > 0 for x in directos[k]]
        if any(tocadas) and not all(tocadas):
            raise SystemExit(f"{k}: el ultimo token esta parcheado en unas preguntas y no en otras")
        norma_directo[k] = round(sum(directos[k]) / len(directos[k]), 4)
        if all(tocadas):
            c = f"{k}_neto"
            deltas[c] = netos[k]
            conds.insert(conds.index(k) + 1, c)

    n = len(ho)
    A, B = list(range(n // 2)), list(range(n // 2, n))
    mean = {c: {h: torch.stack([deltas[c][i] for i in idx]).mean(0) for h, idx in (("A", A), ("B", B))}
            for c in conds}
    n_layers = next(iter(mean.values()))["A"].shape[0]
    cosm = {}
    for x in conds:
        for y in conds:
            v = 0.5 * (cosl(mean[x]["A"], mean[y]["B"]) + cosl(mean[x]["B"], mean[y]["A"]))
            cosm[f"{x}~{y}"] = [round(float(t), 4) for t in v]
    rel = {c: [round(float(t), 4) for t in torch.stack(deltas[c]).norm(dim=2).mean(0)] for c in conds}
    rep = {"lang": args.lang, "n": n, "n_capas": n_layers - 1, "condiciones": conds,
           "cos_crossfit": cosm, "norma_delta_media": rel, "model": args.model,
           "patches": {k: float(v.float().norm()) for k, v in patches.items()},
           "anchors": anchors,
           "norma_directo_ultimo_token": norma_directo,
           "nota_neto": ("<k>_neto = delta - termino directo del parche en el ultimo token. "
                         "Exacto en las capas 0..L-1; en la capa L (hidden_states[-1]) HF ya "
                         "aplico la norma final, asi que ahi la resta no es exacta.")}
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(rep, f, indent=2)

    capas = sorted(set([0, 1, n_layers // 4, n_layers // 2, (3 * n_layers) // 4, n_layers - 1]))
    print(f"\n{args.lang}  n={n}  capas mostradas {capas}  (diagonal = techo split-half)")
    for x in conds:
        for y in conds:
            if conds.index(y) < conds.index(x):
                continue
            print(f"  cos({x:>7}, {y:<7}) " + "  ".join(f"L{l}:{cosm[f'{x}~{y}'][l]:+.2f}" for l in capas))
    print(f"\nguardado: {args.out}")


if __name__ == "__main__":
    main()
