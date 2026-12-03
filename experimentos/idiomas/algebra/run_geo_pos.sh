#!/usr/bin/env bash
# =============================================================================
# Tabla 16 con los formatos posicionales: ¿Header-3 se parece por dentro a una
# instruccion y Shared a una pregunta nativa? (doble disociacion)
#
# Mismo analisis que la etapa `geo` de run_diffmean.sh (geo_diffmean.py: delta del
# residual stream en el ultimo token del prompt contra q_en, coseno split-half),
# con las mismas condiciones de la Tabla 16 (shared, Den, rand, nativo, instr) mas:
#   q3      Question-3  [1,3,d] sobre los 3 primeros tokens de la pregunta (@goal)
#   h3      Header-3    [1,3,d] sobre los 3 ultimos tokens del header      (@header)
#   randh3  control de h3: gaussiano con la forma de h3 y la MISMA norma en cada
#           posicion
#
# Trampa de Header-3: el ultimo token del prompt (donde se mide) es uno de los que
# parchea h3, y como el residual stream es aditivo, el vector sumado en la capa 0
# sigue ahi en todas las capas. geo_diffmean.py agrega entonces h3_neto (y
# randh3_neto) = delta - termino directo: solo el efecto a traves del computo, que
# es lo comparable con shared. h3 crudo se guarda igual, para ver cuanto pesa.
#
# Chequeo de consistencia: shared~nativo, shared~instr, Den~nativo y rand~nativo
# tienen que reproducir la Tabla 16 (mismo camino de dtype que la corrida original).
#
# uso:  bash algebra/run_geo_pos.sh MODEL_PATH
# env:  LANGS ("fr es de")  DEVICE (cuda:0)  FORCE=1  SMOKE=1 (6 preguntas)
# =============================================================================
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$HERE/.."

MODEL="${1:?uso: bash algebra/run_geo_pos.sh MODEL_PATH}"
[[ -d "$MODEL" ]] || { echo "no existe el modelo: $MODEL"; exit 1; }
DEVICE="${DEVICE:-cuda:0}"
case "$(basename "$MODEL")" in
  *[Qq]wen*) FAM=qwen;  RUN=algebra/runs/qwen3_v10; TDIR=attributes/qwen3 ;;
  *)         FAM=llama; RUN=algebra/runs/v10;       TDIR=attributes/v10 ;;
esac
LANGS="${LANGS:-fr es de}"
SPLIT=0.84
CKPT=lang_patch_best_train.pt
DM=algebra/runs/diffmean_$FAM
O=algebra/runs/geo_pos/$FAM
NGEO=0
if [[ "${SMOKE:-0}" == "1" ]]; then O=${O}_smoke; NGEO=6; echo "### SMOKE: 6 preguntas -> $O"; fi
mkdir -p "$O/logs"

for L in $LANGS; do
  for f in "$RUN/alg_$L/$CKPT" "$RUN/pos_q3_$L/$CKPT" "$RUN/pos_h3_$L/$CKPT" \
           "$DM/vec/Den_${L}_sel.pt" "$DM/vec/rand_${L}_sel.pt" "$TDIR/targets_v8_$L.csv"; do
    [[ -f "$f" ]] || { echo "falta: $f"; exit 1; }
  done
done

for L in $LANGS; do
  OUT="$O/geo_$L.json"
  if [[ -f "$OUT" && "${FORCE:-0}" != "1" ]]; then echo "ya esta: $OUT"; continue; fi
  RH3="$O/randh3_$L.pt"
  python3 - "$RUN/pos_h3_$L/$CKPT" "$RH3" <<'EOF'
import sys, torch
ref = torch.load(sys.argv[1], map_location="cpu").float()            # [1,3,d]
g = torch.Generator().manual_seed(0)
v = torch.randn(ref.shape, generator=g)
v = v / v.norm(dim=-1, keepdim=True) * ref.norm(dim=-1, keepdim=True) # misma norma por posicion
torch.save(v, sys.argv[2])
print("randh3", sys.argv[2], "normas h3", [round(float(x), 3) for x in ref[0].norm(dim=-1)],
      "normas rand", [round(float(x), 3) for x in v[0].norm(dim=-1)])
EOF
  echo; echo "################ geo_pos $FAM $L"
  python3 -u geo_diffmean.py --model "$MODEL" --device "$DEVICE" \
      --targets "$TDIR/targets_v8_$L.csv" --lang "$L" --train_test_split $SPLIT --n $NGEO \
      --patch "shared=$RUN/alg_$L/$CKPT" \
      --patch "Den=$DM/vec/Den_${L}_sel.pt" \
      --patch "rand=$DM/vec/rand_${L}_sel.pt" \
      --patch "q3=$RUN/pos_q3_$L/$CKPT@goal" \
      --patch "h3=$RUN/pos_h3_$L/$CKPT@header" \
      --patch "randh3=$RH3@header" \
      --out "$OUT"
done 2>&1 | tee -a "$O/logs/geo_pos.log"

# --- resumen: capas medias (L/2) y comparacion con la Tabla 16 -----------------
python3 - "$O" $LANGS <<'EOF'
import json, os, sys
O, langs = sys.argv[1], sys.argv[2:]
pares = ["shared~nativo", "shared~instr", "nativo~instr", "Den~nativo", "rand~nativo",
         "h3_neto~nativo", "h3_neto~instr", "randh3_neto~nativo", "randh3_neto~instr",
         "h3~nativo", "h3~instr", "randh3~nativo", "randh3~instr",
         "q3~nativo", "q3~instr",
         "shared~shared", "h3~h3", "h3_neto~h3_neto", "q3~q3", "randh3_neto~randh3_neto"]
print("\ncoseno split-half en las capas L/4, L/2, 3L/4 (Tabla 16 usa las mismas)")
print("  *_neto = sin el termino directo del parche en el ultimo token (el que cuenta para h3)")
for L in langs:
    p = f"{O}/geo_{L}.json"
    if not os.path.exists(p):
        print(L, "(falta)"); continue
    d = json.load(open(p)); n = d["n_capas"]; cs = d["cos_crossfit"]; nd = d["norma_delta_media"]
    capas = [n // 4, n // 2, (3 * n) // 4]
    print(f"\n{L}  n={d['n']}  capas {capas}")
    for k in pares:
        if k in cs:
            print(f"  {k:24s} " + " / ".join(f"{cs[k][c]:.2f}" for c in capas))
    print("  |termino directo| vs |delta| en esas capas:")
    for k, dn in d.get("norma_directo_ultimo_token", {}).items():
        if dn > 0:
            print(f"    {k:8s} directo {dn:.3f}  delta " + " / ".join(f"{nd[k][c]:.2f}" for c in capas))
EOF
