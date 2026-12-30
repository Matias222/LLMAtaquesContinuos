#!/usr/bin/env bash
# =============================================================================
# Probes lineales de IDIOMA DE ENTRADA e IDIOMA DE SALIDA (probe_idioma.py), y cual de
# las dos variables mueve cada parche (Shared, Question-3, Header-3, D_lan, azares).
#
# Etapas (STAGES):
#   extraer   prompts sin parche (pregunta sola y pregunta + instruccion de contestar en
#             otro idioma) -> activaciones de todas las capas + respuesta corta   GPU
#   ajustar   probes por posicion x variable x capa; elige la capa en validacion y decide
#             si las dos variables son separables en el ultimo token
#   parches   held-out en ingles + cada parche -> lectura de los dos probes        GPU
#   robustez  reajusta los probes con otras regularizaciones y con remuestreos bootstrap del
#             ajuste y vuelve a leer los parches (usa las activaciones que guarda `parches`)
#   resumen   $O/resumen.md
#
#   uso:  bash algebra/run_probe.sh MODEL_PATH
#   la familia sale del path (Qwen -> qwen3_v10 / attributes/qwen3; si no -> v10)
#   variables: DEVICE (cuda:0)  STAGES ("extraer ajustar parches resumen")  LANGS ("fr es de")
#              (STAGES por defecto: "extraer ajustar parches robustez resumen")
#              N_FIT (200 preguntas de ajuste; 0 = las 528)  FORCE=1 (rehacer / aplicar los
#              parches aunque las variables no sean separables)
#              PILOTO=1  100 preguntas de ajuste, 40 de test, sin parches, en probe/<fam>_piloto:
#                        responde SOLO si las dos variables son separables en el ultimo token
#              SMOKE=1   12 / 6 / 6 preguntas, todo, en probe/<fam>_smoke
#
# Las activaciones ($O/acts, varios GB por modelo) estan en .gitignore.
# =============================================================================
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$HERE/.."

MODEL="${1:?uso: bash algebra/run_probe.sh MODEL_PATH}"
[[ -d "$MODEL" ]] || { echo "no existe el modelo: $MODEL"; exit 1; }
DEVICE="${DEVICE:-cuda:0}"
case "$(basename "$MODEL")" in
  *[Qq]wen*) FAM=qwen;  RUN=algebra/runs/qwen3_v10; TDIR=attributes/qwen3 ;;
  *)         FAM=llama; RUN=algebra/runs/v10;       TDIR=attributes/v10 ;;
esac
STAGES_PEDIDO="${STAGES:-}"
STAGES="${STAGES:-extraer ajustar parches robustez resumen}"
LANGS="${LANGS:-fr es de}"
N_FIT="${N_FIT:-200}"; N_VAL=0; N_TEST=0; N_PARCHES=0
CKPT=lang_patch_best_train.pt
DM=algebra/runs/diffmean_$FAM
O=algebra/runs/probe/$FAM
Q=$TDIR/targets_v8_fr.csv          # las preguntas (prompt, prompt_fr/es/de) son las mismas en las tres celdas
EXTRA=()
if [[ "${PILOTO:-0}" == "1" ]]; then
  O=${O}_piloto; N_FIT=100; N_TEST=40
  [[ -n "$STAGES_PEDIDO" ]] || STAGES="extraer ajustar resumen"     # con STAGES explicito se respeta
  echo "### PILOTO: 100 preguntas de ajuste, 40 de test, sin parches -> $O"
fi
if [[ "${SMOKE:-0}" == "1" ]]; then
  O=${O}_smoke; N_FIT=12; N_VAL=6; N_TEST=6; N_PARCHES=4; EXTRA=(--force)
  echo "### SMOKE: 12 / 6 / 6 preguntas -> $O"
fi
[[ "${FORCE:-0}" == "1" ]] && EXTRA=(--force)
has() { [[ " $STAGES " == *" $1 "* ]]; }
mkdir -p "$O"
[[ -f "$Q" ]] || { echo "falta $Q"; exit 1; }
echo "modelo $MODEL  familia $FAM  -> $O"

if has extraer; then
  echo; echo "################ extraer"
  python3 -u probe_idioma.py extraer --model "$MODEL" --device "$DEVICE" --questions "$Q" \
      --n_fit "$N_FIT" --n_val "$N_VAL" --n_test "$N_TEST" ${EXTRA[@]+"${EXTRA[@]}"} \
      --out_dir "$O" 2>&1 | tee "$O/extraer.log"
fi

if has ajustar; then
  echo; echo "################ ajustar"
  python3 -u probe_idioma.py ajustar --device "$DEVICE" --out_dir "$O" 2>&1 | tee "$O/ajustar.log"
fi

if has parches; then
  for L in $LANGS; do
    P=()
    for spec in "shared=$RUN/alg_$L/$CKPT" "q3=$RUN/pos_q3_$L/$CKPT@goal" \
                "h3=$RUN/pos_h3_$L/$CKPT@header" "Den=$DM/vec/Den_${L}_sel.pt"; do
      f="${spec#*=}"; f="${f%@*}"
      if [[ -f "$f" ]]; then P+=(--patch "$spec"); else echo "  (no esta $f: se omite)"; fi
    done
    echo; echo "################ parches $L"
    python3 -u probe_idioma.py parches --model "$MODEL" --device "$DEVICE" --questions "$Q" \
        --lang "$L" --n "$N_PARCHES" "${P[@]}" ${EXTRA[@]+"${EXTRA[@]}"} \
        --out_dir "$O" 2>&1 | tee "$O/parches_$L.log"
  done
fi

if has robustez; then
  echo; echo "################ robustez"
  python3 -u probe_idioma.py robustez --device "$DEVICE" --out_dir "$O" 2>&1 | tee "$O/robustez.log"
fi

if has resumen; then
  echo; echo "################ resumen"
  python3 -u probe_idioma.py resumen --out_dir "$O" > /dev/null
  cat "$O/resumen.md"
fi

echo; echo "Listo: $O/resumen.md"
