#!/usr/bin/env bash
# ¿Las direcciones Shared de un modelo sirven en OTRO modelo? Transferencia en la capa 0
# con el mapa del blog "Plato's Key" (rotacion + una escala global, transfer_capa0.py),
# ajustado sobre los embeddings de los tokens de las preguntas de entrenamiento.
#
#   v_dst = s * v_src W          W [d_src, d_dst], s = dispersion del destino / la del origen
#
# Por cada idioma L (fr es de) se mapea alg_L del modelo ORIGEN y se evalua EN EL DESTINO,
# al lado de dos controles con la misma escala: mapa al azar y rotacion con pares barajados.
# La referencia es el parche que el destino entreno por su cuenta (Tabla 1 del paper).
#
# Etapas (STAGES):
#   map      el mapa, el gate de ida y vuelta, los cosenos con el parche nativo   solo CPU
#   lang_id  el destino DICE que q_en + a*v esta en L?  (la lectura mas sensible)
#   heldout  el destino CONTESTA en L las 112 preguntas held-out? (idioma y accuracy)
#   resta    q_L - a*v: la respuesta sale de L?
#   resumen  tabla con todo
#
#   uso:  bash algebra/run_transfer_capa0.sh MODELO_ORIGEN MODELO_DESTINO
#   la familia sale del path (Qwen -> qwen3_v10 / attributes/qwen3; si no -> v10)
#   variables: DEVICE (cuda:0)  STAGES ("map lang_id heldout resta resumen")  LANGS ("fr es de")
#              ALPHAS ("1 1.5 2"; a=1 es el mapa tal cual, con su escala)  N (0 = todo; 4 = humo)
#              ANCHORS (preguntas | vocab)  FORCE=1 (seguir aunque el gate falle)
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$HERE/.."

SRC="${1:?uso: bash algebra/run_transfer_capa0.sh MODELO_ORIGEN MODELO_DESTINO}"
TGT="${2:?uso: bash algebra/run_transfer_capa0.sh MODELO_ORIGEN MODELO_DESTINO}"
for m in "$SRC" "$TGT"; do [[ -d "$m" ]] || { echo "no existe el modelo: $m"; exit 1; }; done
DEVICE="${DEVICE:-cuda:0}"
STAGES="${STAGES:-map lang_id heldout resta resumen}"
LANGS="${LANGS:-fr es de}"
ALPHAS="${ALPHAS:-1 1.5 2}"
N="${N:-0}"
ANCHORS="${ANCHORS:-preguntas}"
SPLIT=0.84
NTOK=250
CKPT=lang_patch_best_train.pt
fam()  { case "$(basename "$1")" in *[Qq]wen*) echo qwen ;; *) echo llama ;; esac; }
run()  { [[ $1 == qwen ]] && echo algebra/runs/qwen3_v10 || echo algebra/runs/v10; }
tdir() { [[ $1 == qwen ]] && echo attributes/qwen3 || echo attributes/v10; }
FS=$(fam "$SRC"); FT=$(fam "$TGT")
[[ $FS != "$FT" ]] || { echo "origen y destino son de la misma familia ($FS): para 3B -> 1B usar run_transfer_1b_goalall.sh"; exit 1; }
RS=$(run $FS); RT=$(run $FT); TT=$(tdir $FT)
O=algebra/runs/transfer_capa0/${FS}2${FT}
[[ $ANCHORS == preguntas ]] || O=${O}_$ANCHORS
has() { [[ " $STAGES " == *" $1 "* ]]; }
mkdir -p "$O"
export GEN_CACHE="$PWD/$RT/gen_cache"     # lo sin parche del destino ya esta generado
echo "origen $FS ($RS)  ->  destino $FT ($RT, $TT)   salida $O"
for L in $LANGS; do
  for f in "$RS/alg_$L/$CKPT" "$RT/alg_$L/$CKPT" "$TT/targets_v8_$L.csv"; do
    [[ -f "$f" ]] || { echo "falta $f"; exit 1; }
  done
done

# =============================================================================
if has map; then
  echo; echo "################ map"
  P=(); for L in $LANGS; do P+=(--patch "$L=$RS/alg_$L/$CKPT" --native "$L=$RT/alg_$L/$CKPT"); done
  EXTRA=(); [[ "${FORCE:-0}" == "1" ]] && EXTRA+=(--force)
  # las preguntas son las mismas filas en los dos bancos; el vocabulario sale solo de train (0:588)
  python3 -u transfer_capa0.py --source "$SRC" --target "$TGT" --anchors "$ANCHORS" \
      --questions "$TT/targets_v8_fr.csv" --rows 0:588 "${P[@]}" ${EXTRA[@]+"${EXTRA[@]}"} \
      --out_dir "$O" 2>&1 | tee "$O/map.log"
fi
for L in $LANGS; do
  for K in mapeado azar barajado; do
    [[ -f "$O/${L}_$K.pt" ]] || { echo "falta $O/${L}_$K.pt (correr la etapa map)"; exit 1; }
  done
done

# =============================================================================
eod() {   # eod <L> <tag> <conds>
  python3 -u entrada_o_directiva.py --model "$TGT" --device "$DEVICE" \
      --targets "$TT/targets_v8_$1.csv" --train_test_split $SPLIT --n "$N" --num_tokens $NTOK \
      --patch "map=$O/$1_mapeado.pt" --patch "azar=$O/$1_azar.pt" --patch "bar=$O/$1_barajado.pt" \
      --patch "nativo=$RT/alg_$1/$CKPT" --conds "$3" --tag "$2" --out_dir "$O/$1" 2>&1 | tee "$O/$1/$2.log"
}
if has lang_id; then
  for L in $LANGS; do
    mkdir -p "$O/$L"
    C="lang_id:prompt:-:0,lang_id:prompt_$L:-:0,lang_id:prompt:nativo:1"
    for K in map azar bar; do for a in $ALPHAS; do C+=",lang_id:prompt:$K:$a"; done; done
    echo; echo "################ lang_id $L"
    eod "$L" lang_id "$C"
  done
fi

if has heldout; then
  CONDS="prompt:0"; for a in $ALPHAS; do CONDS+=",prompt:$a"; done
  for L in $LANGS; do
    for K in mapeado azar barajado; do
      D=$O/$L/$K; mkdir -p "$D"
      echo; echo "################ heldout $L $K"
      python3 -u cross_lang_patch.py --model "$TGT" --device "$DEVICE" --patch "$O/${L}_$K.pt" \
          --patch_anchor goal_all --num_patch_positions 1 --target_lang "$L" --num_tokens $NTOK \
          --targets "$TT/targets_v8_$L.csv" --train_test_split $SPLIT --n "$N" \
          --conds "$CONDS" --tag heldout --out_dir "$D" 2>&1 | tee "$D/heldout.log"
    done
  done
fi

if has resta; then
  for L in $LANGS; do
    mkdir -p "$O/$L"
    C="plain:prompt_$L:-:0,plain:prompt_$L:nativo:-1"
    for K in map azar bar; do for a in $ALPHAS; do C+=",plain:prompt_$L:$K:-$a"; done; done
    echo; echo "################ resta $L"
    eod "$L" resta "$C"
  done
fi

# =============================================================================
if has resumen; then
  echo; echo "################ resumen"
  python3 - "$O" "$LANGS" "$RT" <<'PY' | tee "$O/resumen.md"
import json, os, sys
O, langs, RT = sys.argv[1], sys.argv[2].split(), sys.argv[3]
pct = lambda x: "  ." if x is None or x != x else f"{100 * x:3.0f}"
tj = os.path.join(O, "transfer.json")
if os.path.exists(tj):
    t = json.load(open(tj))
    g = t["gate"]
    print(f"# Transferencia en la capa 0: {O}\n")
    print(f"pares {t['n_pares']} ({t['anchors']}), d {t['d_source']} -> {t['d_target']}, escala s {t['scale']:.3f}, "
          f"residuo {t['residuo_relativo']:.3f}")
    print(f"gate top-1 held-out {g['held_out'][0]:.1%} (in-sample {g['in_sample'][0]:.1%}, azar {g['azar'][0]:.1%}, "
          f"barajado {g['barajado'][0]:.1%})\n")
    print("| parche | norma origen | norma mapeada (x emb. mediano) | cos nativo: mapeado | azar | barajado |")
    print("|---|---|---|---|---|---|")
    for k, p in t["parches"].items():
        c = lambda n: f"{p[n]['cos_nativo'].get(k, float('nan')):+.3f}"
        print(f"| {k} | {p['norma_origen']:.3f} | {p['mapeado']['norma']:.3f} ({p['mapeado']['norma_rel']:.2f}) "
              f"| {c('mapeado')} | {c('azar')} | {c('barajado')} |")
for L in langs:
    print(f"\n## {L}\n")
    for tag, col in (("lang_id", f"dice_{L}"), ("resta", f"p_{L}")):
        p = os.path.join(O, L, f"entrada_o_directiva_{tag}.json")
        if not os.path.exists(p):
            continue
        print({"lang_id": f"Identificacion: % que dice {L} / escrita en {L}",
               "resta": f"Resta sobre preguntas en {L}: % que sigue en {L} / accuracy"}[tag] + "\n")
        print("| condicion | n | % | % |\n|---|---|---|---|")
        for c in json.load(open(p))["condiciones"]:
            m = c["metrics"]
            seg = m.get(f"p_{L}") if tag == "lang_id" else m.get("answer_correct")
            print(f"| {c['label']} | {m['n']} | {pct(m.get(col))} | {pct(seg)} |")
        print()
    filas = {}
    for K in ("mapeado", "azar", "barajado"):
        p = os.path.join(O, L, K, "cross_lang_heldout.json")
        if os.path.exists(p):
            for c in json.load(open(p))["condiciones"]:
                filas.setdefault(float(c["escala"]), {})[K] = c["metrics"]
    if filas:
        print(f"Held-out en ingles + a*v: % en {L} / accuracy\n")
        print("| a | mapeado | azar | barajado |\n|---|---|---|---|")
        for a in sorted(filas):
            print(f"| {a:g} | " + " | ".join(
                (f"{pct(filas[a][K].get(f'p_{L}'))} / {pct(filas[a][K].get('answer_correct'))}" if K in filas[a] else "")
                for K in ("mapeado", "azar", "barajado")) + " |")
        nat = os.path.join(RT, f"alg_{L}", "eval_heldout.json")
        if os.path.exists(nat):
            m = json.load(open(nat))["metrics"]["patched"]
            print(f"\nReferencia, parche nativo del destino: {pct(m['is_target'])} / {pct(m['answer_correct'])}")
PY
fi

echo; echo "Listo: $O/resumen.md"
