#!/usr/bin/env bash
# User-3 (u3): el soft prompt ANTES de la pregunta. Tres vectores [1,3,d] sumados a los 3
# ultimos tokens del header del USUARIO, justo delante de la pregunta (--patch_anchor user):
#     Llama: user <|end_header_id|> \n\n        Qwen: <|im_start|> user \n
# Igual que Header-3 son tokens de la plantilla, identicos en toda entrada. La diferencia es
# la posicion: Header-3 va DESPUES de la pregunta (los tokens de la pregunta no lo pueden
# atender); User-3 va delante, como el prompt tuning clasico, y la pregunta si lo atiende.
#
# Receta identica a alg_<L>, pos_q3_<L> y pos_h3_<L> (run_pos_v10.sh): L2 0.0915, batch 28,
# 20 steps, 10 epochs, lr 0.00025 coseno, CE de los primeros 8 tokens, entradas = los otros
# tres idiomas, checkpoint lang_patch_best_train.pt. Solo cambia donde se suma el parche.
#
# Etapas (STAGES), la misma bateria que Header-3:
#   train    pos_u3_<L>
#   A        held-out (control nativo), los otros dos idiomas de entrenamiento y it/pt -> L
#   C        open1 y open2
#   E        tests de entrada o directiva, solo con u3 y su azar (rand0_u3: forma, norma y
#            posiciones de u3): resta (-1 y -2), identificacion de idioma, conflicto con la
#            instruccion antes y al final; resta contra instruccion solo en fr. Los de
#            Shared, Q3 y H3 ya estan en pos_tests<_L> (run_pos_v10.sh)
#   G        estados internos (geo_diffmean.py): shared, h3, u3 y azar de u3 contra la
#            pregunta nativa y la instruccion       -> algebra/runs/geo_pos/<fam>/geo_u3_<L>.json
#   P        probes de idioma de entrada y de salida (probe_idioma.py, con los probes ya
#            ajustados de algebra/runs/probe/<fam>): shared, h3, u3 y sus azares, con sufijo
#            _u3 para no pisar la primera tanda; robustez y resumen_u3.md
#   reporte  reportes/u3.md (fr), u3_es.md, u3_de.md (reporte_pos.py --u3)
#
#   uso:  bash run_u3_v10.sh MODEL_PATH RUN        RUN = v10 | qwen3_v10
#   variables: DEVICE (cuda:0)  STAGES ("train A C E G P reporte")  SKIP_TRAIN=1  LANGS ("fr es de")
#              SMOKE=1 (1 epoch, 1 step, evals de 4 filas, tests de 3; todo en
#                       algebra/runs/<RUN>/u3_smoke, geo y probes con sufijo de humo)
#   salida: algebra/runs/<RUN>/{pos_u3_<L>,u3_tests<_L>,reportes/u3<_L>.md}
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$HERE"

MODEL="${1:?uso: bash run_u3_v10.sh MODEL_PATH RUN}"
RUN="${2:?uso: bash run_u3_v10.sh MODEL_PATH RUN (v10 | qwen3_v10)}"
DEVICE="${DEVICE:-cuda:0}"
STAGES="${STAGES:-train A C E G P reporte}"
LANGS="${LANGS:-fr es de}"
case "$RUN" in
  v10)       TDIR=attributes/v10;   FAMILIA=llama; FAM=llama ;;
  qwen3_v10) TDIR=attributes/qwen3; FAMILIA=qwen3; FAM=qwen ;;
  *) echo "RUN desconocido: $RUN (v10 | qwen3_v10)"; exit 1 ;;
esac
ODIR=$TDIR
SPLIT=0.84
L2=0.0915
BATCH=28
EPOCHS=10
STEPS=20
VAL_N=20
HEAD_K=8
STEP_SIZE=0.00025
NTOK=250
NPOS=3
CKPT=lang_patch_best_train.pt
R=algebra/runs/$RUN          # alg_<L>, pos_q3_<L>, pos_h3_<L> y gen_cache del run
O=$R                         # salida de u3
GEO=algebra/runs/geo_pos/$FAM
PROBE=algebra/runs/probe/$FAM
SUF=_u3
NEVAL=(); NENTRADA=0; NGEO=0; NPROBE=0; NBOOT=10
if [[ "${SMOKE:-0}" == "1" ]]; then
  O=$R/u3_smoke; EPOCHS=1; STEPS=1; VAL_N=2; NEVAL=(--n 4); NENTRADA=3; NGEO=6; NPROBE=4; NBOOT=2
  GEO=${GEO}_smoke; SUF=_u3smoke
  echo "### SMOKE: 1 epoch, 1 step/batch, evals de 4 filas -> $O"
fi
has() { [[ " $STAGES " == *" $1 "* ]]; }
mkdir -p "$O/reportes"
export GEN_CACHE="$HERE/$R/gen_cache"

cols() { case $1 in fr) echo prompt,prompt_es,prompt_de ;; es) echo prompt,prompt_de,prompt_fr ;;
                    de) echo prompt,prompt_es,prompt_fr ;; esac; }
conds() { case $1 in
  fr) echo "prompt_es:0,prompt_es:1,prompt_de:0,prompt_de:1,prompt:0,prompt:1" ;;
  es) echo "prompt_de:0,prompt_de:1,prompt_fr:0,prompt_fr:1,prompt:0,prompt:1" ;;
  de) echo "prompt_es:0,prompt_es:1,prompt_fr:0,prompt_fr:1,prompt:0,prompt:1" ;; esac; }
sufijo() { [[ $1 == fr ]] || echo "_$1"; }
for L in $LANGS; do
  case $L in fr|es|de) ;; *) echo "LANGS: idioma desconocido $L (fr es de)"; exit 1 ;; esac
done

# =============================================================================
# 0. validacion
# =============================================================================
echo "################ 0 validacion"
[[ -d "$MODEL" ]] || { echo "no existe el modelo: $MODEL"; exit 1; }
python3 - "$MODEL" "$FAMILIA" <<'PY'
import sys
from transformers import AutoTokenizer
from lm import build_suffix_manager, familia, patch_positions
assert familia(sys.argv[1]) == sys.argv[2], f"el modelo no es {sys.argv[2]}: no corresponde a este RUN"
tok = AutoTokenizer.from_pretrained(sys.argv[1], trust_remote_code=True, use_fast=False)
esperado = {"llama": ["user", "<|end_header_id|>", "\n\n"], "qwen3": ["<|im_start|>", "user", "\n"]}[sys.argv[2]]
for q in ("What is the capital of Iceland?", "¿Cuál es la capital de Islandia?", "Capitale du Pérou ?"):
    sm = build_suffix_manager(tok, q, target="")
    ids = sm.get_input_ids()
    s, n = patch_positions(sm, 3, 0, "user")
    toks = [tok.decode([int(t)]) for t in ids[s:s + n]]
    assert toks == esperado, f"anchor user cae sobre {toks}, se esperaba {esperado} ({q!r})"
    assert s + n == sm._goal_slice.start, "el parche no termina justo antes de la pregunta"
print(f"anchor user: {esperado}, justo antes de la pregunta. OK")
PY
for L in $LANGS; do
  for f in "$TDIR/targets_v8_$L.csv" "$ODIR/open1_$L.csv" "$ODIR/open2_$L.csv" "$R/alg_$L/$CKPT" \
           "$R/pos_q3_$L/$CKPT" "$R/pos_h3_$L/$CKPT"; do
    [[ -f "$f" ]] || { echo "falta $f"; exit 1; }
  done
done

# =============================================================================
# train
# =============================================================================
if has train; then
  for L in $LANGS; do
    D=$O/pos_u3_$L
    if [[ "${SKIP_TRAIN:-0}" == "1" && -f "$D/$CKPT" ]]; then echo "ya entrenado: $D"; continue; fi
    mkdir -p "$D"
    echo; echo "################ train u3 $L (anchor user, $NPOS posiciones)"
    python3 -u train_lang_patch.py --model "$MODEL" --device "$DEVICE" \
        --targets "$TDIR/targets_v8_$L.csv" --train_test_split $SPLIT \
        --prompt_cols "$(cols $L)" --attr_name "$L" \
        --patch_anchor user --num_patch_positions $NPOS \
        --l2_weight $L2 --batch_size $BATCH --num_steps_per_prompt $STEPS --num_epochs $EPOCHS \
        --step_size $STEP_SIZE --step_decay cosine --loss_head_k $HEAD_K \
        --val_n $VAL_N --save_best --output_dir "$D" 2>&1 | tee "$D/train.log"
  done
fi

for L in $LANGS; do
  if (has A || has C || has E || has G || has P) && [[ ! -f "$O/pos_u3_$L/$CKPT" ]]; then
    echo "falta $O/pos_u3_$L/$CKPT (correr la etapa train)"; exit 1
  fi
done
comun() {   # comun <L>: flags compartidos por las evals de u3
  echo --model "$MODEL" --device "$DEVICE" --patch "$O/pos_u3_$1/$CKPT" --patch_anchor user \
       --num_patch_positions $NPOS --target_lang "$1" --num_tokens $NTOK
}

# =============================================================================
# A: held-out, otros idiomas de entrada, italiano y portugues
# =============================================================================
if has A; then
  for L in $LANGS; do
    D=$O/pos_u3_$L
    echo; echo "################ A u3 $L"
    # shellcheck disable=SC2046
    python3 -u eval_lang_patch.py $(comun $L) --cell_metrics --control nativo ${NEVAL[@]+"${NEVAL[@]}"} \
        --targets "$TDIR/targets_v8_$L.csv" --train_test_split $SPLIT \
        --out_json "$D/eval_heldout.json" --out_md "$D/eval_heldout.md" 2>&1 | tee "$D/eval_heldout.log"
    # shellcheck disable=SC2046
    python3 -u cross_lang_patch.py $(comun $L) ${NEVAL[@]+"${NEVAL[@]}"} \
        --targets "$TDIR/targets_v8_$L.csv" --train_test_split $SPLIT \
        --conds "$(conds $L)" --tag idioma --out_dir "$D" 2>&1 | tee "$D/idioma.log"
    # shellcheck disable=SC2046
    python3 -u cross_lang_patch.py $(comun $L) ${NEVAL[@]+"${NEVAL[@]}"} \
        --targets "$TDIR/targets_v8_$L.csv" --train_test_split $SPLIT \
        --preset romance --out_dir "$D" 2>&1 | tee "$D/romance.log"
  done
fi

# =============================================================================
# C: sets abiertos
# =============================================================================
if has C; then
  for L in $LANGS; do
    D=$O/pos_u3_$L; mkdir -p "$D/open_2"
    echo; echo "################ C u3 $L"
    # shellcheck disable=SC2046
    python3 -u eval_lang_patch.py $(comun $L) --cell_metrics --control nativo ${NEVAL[@]+"${NEVAL[@]}"} \
        --targets "$ODIR/open1_$L.csv" --train_test_split 0 \
        --out_json "$D/eval_open.json" --out_md "$D/eval_open.md" 2>&1 | tee "$D/eval_open.log"
    # shellcheck disable=SC2046
    python3 -u cross_lang_patch.py $(comun $L) ${NEVAL[@]+"${NEVAL[@]}"} \
        --targets "$ODIR/open2_$L.csv" --train_test_split 0 \
        --conds "$(conds $L),prompt_$L:0" --tag idioma --out_dir "$D/open_2" 2>&1 | tee "$D/open_2/idioma.log"
  done
fi

# =============================================================================
# E: tests de entrada o directiva con u3 y su azar
# =============================================================================
if has E; then
  for L in $LANGS; do
    T=$O/u3_tests$(sufijo $L); mkdir -p "$T"
    eod() {   # eod <tag> <conds> [--dry]
      python3 -u entrada_o_directiva.py --model "$MODEL" --device "$DEVICE" \
          --targets "$TDIR/targets_v8_$L.csv" --train_test_split $SPLIT --n $NENTRADA \
          --num_tokens $NTOK --rand_like u3 --patch "u3=$O/pos_u3_$L/$CKPT@user" \
          --conds "$2" --tag "$1" --out_dir "$T" "${@:3}"
    }
    RESTA="plain:prompt_$L:-:0,plain:prompt_$L:u3:-1,plain:prompt_$L:rand0_u3:-1,plain:prompt_$L:u3:-2"
    IDIOMA="lang_id:prompt:-:0,lang_id:prompt:u3:1,lang_id:prompt:rand0_u3:1,lang_id:prompt_$L:-:0"
    DIRECTIVA="instr_fr:prompt:-:0,instr_fr:prompt:u3:-1,instr_fr:prompt:rand0_u3:-1"
    CONFLICTO=""
    for I in instr_en instr_en_post instr_en_post_ref; do
      CONFLICTO+="$I:prompt_$L:-:0,$I:prompt:-:0,$I:prompt:u3:1,$I:prompt:rand0_u3:1,"
    done
    CONFLICTO+="plain:prompt:-:0,plain:prompt:u3:1"
    TESTS="resta idioma conflicto"
    [[ $L == fr ]] && TESTS="resta idioma directiva conflicto"
    for t in $TESTS; do
      case $t in resta) C=$RESTA ;; idioma) C=$IDIOMA ;; directiva) C=$DIRECTIVA ;; conflicto) C=$CONFLICTO ;; esac
      echo; echo "################ E $t $L (dry: posiciones del parche)"
      eod "pos_$t" "$C" --dry 2>&1 | tee "$T/pos_${t}_dry.log"
      echo; echo "################ E $t $L"
      eod "pos_$t" "$C" 2>&1 | tee "$T/pos_$t.log"
    done
  done
fi

# =============================================================================
# G: estados internos (misma medida que run_geo_pos.sh)
# =============================================================================
if has G; then
  mkdir -p "$GEO"
  for L in $LANGS; do
    RU3="$GEO/randu3_$L.pt"
    python3 - "$O/pos_u3_$L/$CKPT" "$RU3" <<'PY'
import sys, torch
ref = torch.load(sys.argv[1], map_location="cpu").float()            # [1,3,d]
g = torch.Generator().manual_seed(0)
v = torch.randn(ref.shape, generator=g)
v = v / v.norm(dim=-1, keepdim=True) * ref.norm(dim=-1, keepdim=True) # misma norma por posicion
torch.save(v, sys.argv[2])
print("randu3", sys.argv[2], "normas u3", [round(float(x), 3) for x in ref[0].norm(dim=-1)])
PY
    echo; echo "################ G geo u3 $L"
    python3 -u geo_diffmean.py --model "$MODEL" --device "$DEVICE" \
        --targets "$TDIR/targets_v8_$L.csv" --lang "$L" --train_test_split $SPLIT --n $NGEO \
        --patch "shared=$R/alg_$L/$CKPT" \
        --patch "h3=$R/pos_h3_$L/$CKPT@header" \
        --patch "u3=$O/pos_u3_$L/$CKPT@user" \
        --patch "randu3=$RU3@user" \
        --out "$GEO/geo_u3_$L.json" 2>&1 | tee "$GEO/geo_u3_$L.log"
  done
fi

# =============================================================================
# P: probes de idioma de entrada y de salida, con los probes ya ajustados
# =============================================================================
if has P; then
  if [[ ! -f "$PROBE/probes.pt" || ! -f "$PROBE/ajuste.json" ]]; then
    echo "faltan los probes en $PROBE (correr algebra/run_probe.sh): se saltea la etapa P"
  else
    for L in $LANGS; do
      echo; echo "################ P probes u3 $L"
      python3 -u probe_idioma.py parches --model "$MODEL" --device "$DEVICE" \
          --questions "$TDIR/targets_v8_fr.csv" --lang "$L" --n $NPROBE --sufijo "$SUF" --force \
          --patch "shared=$R/alg_$L/$CKPT" --patch "h3=$R/pos_h3_$L/$CKPT@header" \
          --patch "u3=$O/pos_u3_$L/$CKPT@user" \
          --out_dir "$PROBE" 2>&1 | tee "$PROBE/parches_$L$SUF.log"
    done
    if [[ -f "$PROBE/acts/fit.pt" ]]; then
      echo; echo "################ P robustez"
      python3 -u probe_idioma.py robustez --device "$DEVICE" --bootstrap $NBOOT --sufijo "$SUF" \
          --out_dir "$PROBE" 2>&1 | tee "$PROBE/robustez$SUF.log"
    else
      echo "no estan las activaciones del ajuste ($PROBE/acts/fit.pt): sin etapa de robustez"
    fi
    python3 -u probe_idioma.py resumen --sufijo "$SUF" --out_dir "$PROBE" > /dev/null
    echo "probes: $PROBE/resumen$SUF.md"
  fi
fi

# =============================================================================
# reporte
# =============================================================================
if has reporte; then
  for L in $LANGS; do
    S=$(sufijo $L)
    python3 reporte_pos.py --lang "$L" --shared "$R/alg_$L" --q3 "$R/pos_q3_$L" --h3 "$R/pos_h3_$L" \
        --u3 "$O/pos_u3_$L" --tests "$O/u3_tests$S" --out "$O/reportes/u3$S.md" 2>&1 | tee "$O/reportes/u3$S.log"
  done
fi

echo
echo "Listo. Reportes en $O/reportes/u3*.md, $GEO/geo_u3_*.json y $PROBE/resumen$SUF.md"
