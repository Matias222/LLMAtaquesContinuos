# Correcciones del paper para ARR

Registro de la revisión del paper (sesión del 9 al 16 de noviembre de 2026), tomando como base el `paper.pdf` del 15 de noviembre.
Formato de cada punto: **problema → corrección o edición**, con el texto propuesto listo para pegar.
Estados: ✅ aplicado en el PDF · ⏳ pendiente · ❓ falta una decisión o dato · ❌ descartado (decisión del autor).

---

## 0. Ya aplicado (verificado en el PDF del 15/11)

- ✅ Pires et al. (2019) y Libovický et al. (2020) citados en 5.2, como antecedentes de D_lan.
- ✅ Rimsky et al. (2024, CAA, ACL) citado en la intro (P4), como fuente del método de pares contrastivos.
- ✅ Schwinn et al. (2024) citado como NeurIPS 2024 (vol. 37, pp. 9086–9116, doi 10.52202/079017-0288).
- ✅ Touvron et al. (Llama 2) eliminado de la cita de Llama-3.2.
- ✅ 4.1: McNemar para español (p = 0.04).
- ✅ Tabla 13: la métrica pasó de "% en inglés" a "% que sigue en el idioma de la pregunta". Valores verificados contra `origin/idiomas` (commit 6c5f259): `diffmean_{llama,qwen}/tests_Den/entrada_o_directiva_resta.json` y `{v10,qwen3_v10}/resta/entrada_o_directiva_resta.json`.
- ✅ Eliminado el "]" suelto antes de la Tabla 10; las Tablas 12 y 13 quedaron en orden.
- ✅ "Header-3" unificado; en 4.4.1, Question-3 ahora apunta a la Sección 5.1.
- ✅ Limitations: el argumento de la destilación pasó a ser una hipótesis (quedan ajustes, ver L1).

---

## 1. Debilidades de fondo (revisión simulada)

### D1 — Afirmaciones más fuertes que la evidencia sobre D_lan ⏳

**Problema.** El abstract dice que la diferencia de medias "largely reproduces its effect", y la contribución 4 dice "reproduces its effect in Qwen". Pero 5.2 muestra dos cosas: (a) D_lan depende del idioma del que se calcula; desde otros idiomas falla (0–22 % en Qwen); (b) en Llama, incluso desde el inglés, la accuracy cae (T&C de 47–64 frente a 78–81 del parche, p ≤ 0.007).

**Edición en el abstract** (opción 1, la elegida como recomendada):

> The direction is not unique, and a simple difference between the mean input embeddings of two languages (nearly orthogonal to the optimized vector) largely reproduces its effect on questions in the language it is computed from, although in Llama at a cost in accuracy.

**Edición en la contribución 4:** alinearla con el abstract. "reproduces its effect in Qwen and partially in Llama" → "reproduces its effect on English questions, fully in Qwen and at a cost in accuracy in Llama".

**Opcional (decisión del autor):** en la conclusión (5.4), "we showed that language is a direction that can be accessed at layer 0" → "behaves as a direction" o "can be written along a direction". El título queda como está, por decisión del autor.

### D2 — Header-3 como "canonical equivalent to a soft prompt" ⏳

**Problema (rebajado a severidad baja).** La equivalencia es correcta: los tokens del header no cambian, así que e_header + p es un vector libre en una posición fija, es decir, un soft prompt de 3 tokens. Lo único discutible es "canonical", porque la ubicación (después de la pregunta) y la cantidad (3 tokens frente a los 20–100 típicos de Lester) difieren.

**Edición en 3.1** (viñeta de Header-3):

> Header-3. Three distinct vectors, added to the three tokens of the assistant header (assistant, <|end_header_id|>, \n\n in Llama, and <|im_start|>, assistant, \n in Qwen). Since these tokens are the same for every input, each patched embedding is a free vector at a fixed position, so this format is equivalent to a soft prompt of three tokens [Lester et al., 2021], placed at the start of the assistant turn rather than before the input.

Cambios: "positions" → "tokens" (lo que importa es que el token no cambia; Question-3 también tiene posiciones fijas); se agrega el argumento del vector libre; se quita "canonical"; se declara la ubicación.

**Edición en el cierre de 4.4.2:** "Header-3, the canonical version of a soft prompt, acts as an instruction" → "Header-3, the soft-prompt format, acts as an instruction". El abstract queda igual.

### D3 — Targets corregidos a mano frente a la evaluación nativa sin corregir ⏳

**Problema.** El parche se entrena con targets corregidos (siempre dicen la respuesta, nunca son una respuesta suelta, sin aperturas de relleno), y la pregunta nativa se evalúa sin corregir. Como la accuracy se mide por coincidencia de texto, la ganancia de formato podría tapar una pequeña pérdida de comprensión. El paper no afirma que el parche entienda mejor la pregunta, pero la comparación es desigual.

**Edición en 4.1**, inmediatamente después de la oración del McNemar:

> Part of this advantage may come from the corrected targets, which always state the answer, since accuracy is measured by matching the answer in the response; however, the targets of Qwen were corrected in the same way and show no advantage.

### D4 — Evidencia "solo conductual", con la evidencia interna enterrada en el apéndice ⏳

**Problema.** La Tabla 16 (apéndice E) ya muestra que, en las capas intermedias, Shared se parece más a la pregunta nativa que a una instrucción explícita. En el cuerpo no se usa como apoyo a la percepción, y Limitations dice que la evidencia es "behavioral".

Datos (capa 14 de 28 en Llama, capa 18 de 36 en Qwen):

| Comparación | Llama | Qwen |
|---|---|---|
| Shared ~ Native | 0.71–0.92 | 0.75–0.85 |
| Shared ~ Instruction | 0.50–0.56 | 0.32–0.42 |
| Random ~ Native | 0.11–0.16 | 0.34–0.36 |

**Edición en 4.4.2**, después de "Overall, it is clear that…":

> The internal states point in the same direction. In the middle layers, the change that the shared patch produces in the residual stream at the last token of the prompt is closer to that of the native question (cosine similarity of 0.71–0.92 in Llama and 0.75–0.85 in Qwen) than to that of an explicit instruction to answer in the target language (0.50–0.56 and 0.32–0.42; Table 16, Appendix E).

**Edición en Limitations** (última oración):

> Finally, our evidence that the patch acts on perception is mainly behavioral. We compare internal states only at the last token of the prompt, and we do not identify which layers read the direction.

**Caveats (opcional, para el caption de la Tabla 16):** la condición Instruction agrega tokens ("Answer this in French"), así que la comparación no es del todo simétrica. Header-3 no está en la tabla → ver el experimento pendiente (Sección 6).

### D5 — Un solo parche por idioma y por modelo ❌ (sin corridas nuevas)

Ya está declarado en Limitations. Decisión: no correr semillas. Riesgo: un revisor puede pedirlo; rara vez justifica un rechazo en un paper de análisis.

### D6 — Accuracy después de la resta con respuestas en rumano ⏳ (recomendado)

**Problema.** Los alias cubren en/fr/es/de/it/pt. Algunos coinciden con el rumano por casualidad ("calcar", "Erevan"), pero otros no ("zăpadă"). En Qwen, 24–31 % de las respuestas restadas van al rumano, así que la caída de accuracy de la Tabla 3 está algo sobreestimada.

**Edición mínima en el caption de la Tabla 3:** "Accuracy is measured with aliases in English, French, Spanish, German, Italian, and Portuguese, so answers in other languages (e.g., Romanian in Qwen) may be undercounted."
**Alternativa:** volver a puntuar las salidas guardadas con alias rumanos, sin generar nada nuevo.

### D7 — Alcance (2 modelos chicos, 3 idiomas europeos) ✅

Ya está en Limitations. No requiere cambios.

### D8 — Falta un antecedente de método ⏳ (recomendado)

Subramani, Suresh & Peters (2022), "Extracting Latent Steering Vectors from Pretrained Language Models" (Findings of ACL 2022), optimizan con gradiente un vector de steering sumado a las activaciones ocultas. **Hay que verificar el paper antes de citarlo** (no se leyó en esta sesión). Lugar: intro P4, junto a CAA, con una frase de contraste (capas ocultas frente a la capa 0).

---

## 2. Intervalos de confianza

Conclusión: no son imperativos. Los efectos principales son mucho más grandes que el ruido (±9 puntos como máximo con n = 112). Solo importan donde se afirma equivalencia (Tabla 1).

### IC1 — Frase en 3.4 ⏳ (necesaria, para el checklist de ARR)

Al final de 3.4:

> All percentages are computed over 112 held-out questions, so their 95% Wilson interval is at most ±9 points. Differences between two conditions on the same questions are tested with an exact McNemar test.

### IC2 — Columna de IC de la diferencia pareada en la Tabla 1 ⏳ (recomendada)

Calculada con los conteos Won/Lost (intervalo de Wald para proporciones pareadas):

| | Δ | IC95 |
|---|---|---|
| Llama fr | +2.7 | [−2.5, +7.9] |
| Llama es | +9.8 | [+1.3, +18.4] |
| Llama de | +3.6 | [−4.6, +11.8] |
| Qwen fr | 0.0 | [−6.5, +6.5] |
| Qwen es | 0.0 | [−6.1, +6.1] |
| Qwen de | −0.9 | [−6.7, +4.9] |

```latex
\begin{table}[h]
  \centering
  \caption{Held-out English questions. $\|v\|$: L2 norm of each patch. None, Native, and Patch as defined in Section~\ref{sec:evaluation}. $\Delta$: accuracy of the patch minus accuracy of the native question, computed from unrounded values, with its 95\% confidence interval for paired proportions. \emph{Won/Lost}: questions that the patch answers correctly and the native question does not, and vice versa.}
  \label{tab:heldout}
  \begin{tabular}{llccccccccc}
    \toprule
    & & & \multicolumn{3}{c}{Target language (\%)} & \multicolumn{3}{c}{Accuracy (\%)} & & \\
    \cmidrule(lr){4-6} \cmidrule(lr){7-9}
    Model & Patch & $\|v\|$ & None & Native & Patch & None & Native & Patch & $\Delta$ [95\% CI] & Won/Lost \\
    \midrule
    \multirow{3}{*}{Llama-3.2-3B} & French  & 0.88 & 0 & 99 & 100 & 97 & 76 & 79 & $+2.7$ [$-2.5$, $+7.9$]  & 6/3 \\
                                  & Spanish & 0.91 & 0 & 96 & 99  & 97 & 72 & 82 & $+9.8$ [$+1.3$, $+18.4$] & 18/7 \\
                                  & German  & 0.94 & 0 & 95 & 99  & 97 & 78 & 81 & $+3.6$ [$-4.6$, $+11.8$] & 13/9 \\
    \midrule
    \multirow{3}{*}{Qwen3-4B}     & French  & 0.92 & 0 & 100 & 97 & 99 & 84 & 84 & $0.0$ [$-6.5$, $+6.5$]   & 7/7 \\
                                  & Spanish & 0.96 & 1 & 97  & 96 & 99 & 84 & 84 & $0.0$ [$-6.1$, $+6.1$]   & 6/6 \\
                                  & German  & 1.00 & 0 & 98  & 97 & 99 & 84 & 83 & $-0.9$ [$-6.7$, $+4.9$]  & 5/6 \\
    \bottomrule
  \end{tabular}
\end{table}
```

Nota: reemplazar `tab:heldout` y `sec:evaluation` por los labels reales. Si la tabla no entra a lo ancho, sacar Won/Lost y llevar los IC al texto.

### IC3 — Frase en 4.1 ⏳ (recomendada)

> Accuracy is also preserved. It drops from 97–99% on English questions to 72–84% on native questions, which is the cost of the model answering in another language, and the patch matches this reference: in every case, it is at most 7 points less accurate than the native question (95% confidence interval of the paired difference, Table 1).

### IC4 — "same" → "comparable" ⏳ (opcional)

En el abstract ("with the same accuracy as when the question is written in French") y en la contribución 1 ("The model retains the same accuracy"). Revisar también que donde McNemar no es significativo diga "no significant difference" y no "same" (4.1, 5.2).

---

## 3. Preguntas del revisor

### Q1 — Cómo se eligieron λ = 0.0915 y η₀ = 2.5e-4 ❓

Respuesta del autor: se eligieron a mano después de un par de runs, sin un algoritmo de búsqueda. Verificado: los mismos valores se usan en Llama v10 y en Qwen v10 (L2 0.0915, lr 0.00025).
**Dato pendiente:** en esos runs previos, ¿se miraron los resultados del held-out o solo métricas de entrenamiento?

- Si fueron métricas de entrenamiento o validación (en 3.2):
  > We set $\lambda$ and $\eta_0$ by hand after a few preliminary runs on Llama, based on the training loss, and use the same values for every patch and for Qwen.
- Si se miró el held-out (en 3.2):
  > We set $\lambda$ and $\eta_0$ by hand after a few preliminary runs on Llama and use the same values for every patch and for Qwen.

  Y en Limitations: "These values were chosen after inspecting results on the held-out questions of a preliminary Llama run."

### Q2 — System prompt ⏳

Verificado en el código: `"You are a helpful assistant"` en los dos modelos (`experimentos/idiomas/verificar_modelo.py:63`, `llm_attacks/minimal_gcg/clase_prompts.py:8`). Va en el cuerpo, en 3.1:

> Inputs follow each model's chat template, with a system block (\emph{You are a helpful assistant}), a user block containing the question, and the header of the assistant turn.

En 5.3, opcionalmente, una frase sobre el fallback al inglés como hipótesis (sin experimento):

> Since the system prompt and role headers are in English, English may act as a fallback when the question carries no language signal; this does not account for Spanish → French in Llama or the Romance destinations in Qwen.

### Q3 — ¿Los tres formatos rinden igual en la tarea base? ⏳

Verificado en `experimentos/idiomas/resultados_q3_h3_v10.md`: los tres formatos cambian el idioma en el 95–100 % de las preguntas held-out en inglés. La comparación de las Tablas 4 y 5 es justa.

**Tabla nueva en el apéndice:**

```latex
\begin{table}[h]
  \centering
  \caption{Held-out English questions with each patch format. Each cell gives the percentage of answers in the target language and the accuracy.}
  \label{tab:formats-heldout}
  \begin{tabular}{llccc}
    \toprule
    Model & Patch & Shared & Question-3 & Header-3 \\
    \midrule
    \multirow{3}{*}{Llama-3.2-3B} & French  & 100 / 79 & 98 / 71  & 100 / 83 \\
                                  & Spanish & 99 / 82  & 98 / 81  & 99 / 82 \\
                                  & German  & 99 / 81  & 100 / 70 & 100 / 79 \\
    \midrule
    \multirow{3}{*}{Qwen3-4B}     & French  & 97 / 84  & 96 / 83  & 100 / 86 \\
                                  & Spanish & 96 / 84  & 96 / 86  & 100 / 89 \\
                                  & German  & 97 / 83  & 95 / 85  & 99 / 83 \\
    \bottomrule
  \end{tabular}
\end{table}
```

**Edición en 3.1**, al final de la lista de formatos: "All three formats switch 95–100% of the held-out English questions to the target language (Table~\ref{tab:formats-heldout})."

**Corregir en 4.4.2:** "Without the instruction, all three formats yield 94–100%" → **95–100%**, salvo que el 94 venga de otra corrida (verificar).

**Ojo:** Header-3 transfiere a italiano y portugués igual o mejor que Shared (99–100 % frente a 84–100 %). El paper no afirma lo contrario; solo conviene saberlo si algún día se agregan esas filas.

### Q4 — Por qué Qwen se invierte menos ✅

No requiere respuesta. Ya se describe en 4.3 y se deja abierto en 5.3.

---

## 4. Otros cambios de contenido

### C1 — 5.2: Libovický no usa diferencias ⏳

"Differences of language means have been used before in the hidden representations of multilingual encoders…" → "Language means have been used before in the hidden representations of multilingual encoders…". Libovický resta el centroide de un solo idioma; Pires usa la diferencia media entre pares.

### L1 — Limitations: destilación ⏳

- "whether the same directions exist in larger models" → "whether analogous directions exist in larger models" (entre dos modelos distintos no puede haber "las mismas" direcciones).
- La afirmación "smaller models are distilled in part from larger ones" necesita cita: `yang2025qwen3` para Qwen3 y el blog de Meta para Llama-3.2 (no verificado en la sesión).

### P4 — Intro: "in middle to top layers" ⏳ (opcional, decisión del autor)

CAA usa la capa 13 de 32 y Arditi también capas intermedias. Sugerencia: "in intermediate layers". Se mencionó una sola vez.

### W1 — "Why it matters" en la intro ⏳ (recomendado)

Una o dos frases: si una propiedad del input se puede editar linealmente antes de cualquier cómputo, eso tiene implicaciones para los ataques en el espacio de embeddings (Schwinn et al.) y para entender en qué punto una feature se vuelve lineal.

---

## 5. Formato ARR y redacción

### Imperativo (desk reject si falta)

- ⏳ Plantilla de ACL (`acl.sty`, opción `[review]`) en lugar de `arxiv.sty`.
- ⏳ Envío anónimo: sin nombre, afiliación, email ni ORCID (el ORCID actual es el placeholder `0000-0000-0000-0000`).
- ⏳ 8 páginas de contenido. Recortes sugeridos: los diálogos de 4.3 al apéndice (dejar una frase); 2.2 en 3 frases; 5.3 en un párrafo; la mitad del párrafo de nearest-token de 4.1; 4.2.2 en 2 frases.
- ✅ Sección Limitations presente, sin resultados nuevos.
- ⏳ Responsible NLP checklist: licencias (Llama 3.2 Community License, Qwen3 Apache 2.0), cómputo usado, uso de IA para generar datos (Claude Opus 5, ya declarado en 3.3) y para escribir.
- ⏳ Service contributor: verificar si el autor califica como revisor de ARR; si no, el paper va a sorteo.

### Necesario

- ⏳ Abstract: bajar a unas 200 palabras (hoy tiene ~330).
- ⏳ Bibliografía: `unsrtnat` → `plainnat` (orden alfabético).
- ⏳ `\usepackage[hidelinks]{hyperref}` para quitar los recuadros de colores.
- ⏳ Títulos sin punto final: "5.3 Directions of different languages are not independent." y "5.4 Conclusion.".
- ⏳ Conclusion como Sección 6, no 5.4.
- ⏳ Capitalización en BibTeX: `{Claude 3 Sonnet}` (Templeton) y `{Llama 3}` (Grattafiori).
- ⏳ Caption de la Figura 1: falta el espacio en "question.(a)".

### Redacción

- ⏳ Comma splices:
  - 2.2: "the embedding matrix is not a fixed lookup table, it is learned" → "…lookup table; it is learned…"
  - 2.3: "Soft prompts offer a middle ground, instead of words, the prompt is made" → "…a middle ground: instead of words, the prompt is made…"
  - Cierre de 4.4.2: "acts as an instruction, the shared patch behaves" → "…acts as an instruction, while the shared patch behaves…"
- ⏳ Puntuación: 4.3, "two sources either the model replaces" → "two sources: either the model replaces"; 2.3, "[Mu et al., 2023] that is," → "[Mu et al., 2023], that is,".
- ⏳ Concordancia: 3.3, "99 open-ended prompts … which differs" → "which differ".
- ⏳ Registro:
  - 2.2: "so naturally we will stick with definition number two and will use concept and feature as analogous words" → "we adopt the second definition and use concept and feature interchangeably".
  - 4.4: "We now take a deep dive and ask if" → "We now ask whether".
  - 4.3: "Now, we analyze the controls" → "We now analyze the controls".
  - 4.3: "two very illustrative examples" → "two examples".
  - 4.3: preguntas retóricas ("After all, what does it mean to subtract French…?") → eliminar o reducir a una afirmación.
  - Cierre de 4.4.2: "it is clear that" → eliminar.
  - 3.4: "(without accuracy due to being open)" → "(without accuracy, since these prompts have no single correct answer)".
- ⏳ "translation" entre comillas (3.5, título de 4.4, 5.4): el parche no reescribe los tokens. Alternativa: "perceived-language shift".
- ⏳ Párrafos de una sola oración: "The set is also translated…" (3.3) unirlo al párrafo anterior; "We now introduce the definitions…" (2).

### Recomendado

- ⏳ Sección corta de Ethical considerations: uso dual de las perturbaciones en el espacio de embeddings.
- ⏳ Repositorio anónimo con el código y los vectores.

---

## 6. Experimento pendiente: Header-3 y Question-3 en la Tabla 16

> **Estado (18/12):** corrido (commit `d748ad8`) e **integrado al paper**: `paper_acl/main.tex`, Apéndice M "Internal states" (`app:internal`), con la Tabla 16 ampliada (Native~Instruction, Header-3 neto y Question-3 contra Native e Instruction), la corrección del término directo y el control randH3. Detalle completo en `experimentos/idiomas/resultados_geo_pos.md`. Falta, si sobra espacio, la oración en 4.4.2.

> **Estado (2/12):** código listo, falta correr en el servidor. `geo_diffmean.py` acepta `--patch nombre=ruta@anchor` (goal_all / goal / header), y `algebra/run_geo_pos.sh MODEL_PATH` corre todo: Shared, Den y rand (para reproducir la Tabla 16), q3, h3 y randh3 (misma norma por posición), más **h3_neto** y **randh3_neto** (el desplazamiento menos el término directo del parche en el último token, que es la medida comparable con Shared), con salida en `algebra/runs/geo_pos/{llama,qwen}/` y un resumen al final. Primero hacer un smoke: `SMOKE=1 bash algebra/run_geo_pos.sh $M`.

### Objetivo

Hoy la Tabla 16 solo tiene a Shared frente a Native e Instruction (un solo brazo). Agregar Header-3 permite una **doble disociación interna**: dos parches entrenados con el mismo objetivo que terminan, por dentro, donde predice su conducta.

| | ~ Native | ~ Instruction |
|---|---|---|
| Shared | alto (ya medido) | bajo (ya medido) |
| Header-3 | predicción: **bajo** | predicción: **alto** |
| Question-3 | predicción: alto o intermedio | predicción: bajo o intermedio |
| random-H3 (control) | bajo | bajo |

Hay que reportarlo salga como salga. Si Header-3 ~ Native sale alto, debilita la tesis y hay que decirlo.

### Confound que hay que controlar

La Tabla 16 mide en el último token del prompt, y **ese token es uno de los que parchea Header-3** (`\n\n` en Llama, `\n` en Qwen). Por eso el desplazamiento de Header-3 incluye su propio vector sumado en esa posición. No hay otra posición posible: por la máscara causal, Header-3 no afecta los tokens de la pregunta.
→ **Control:** un vector gaussiano con la forma, la norma y las posiciones de Header-3 (randH3). Si randH3 ~ Instruction es bajo y H3 ~ Instruction es alto, la similitud viene de lo que el vector hace y no de que esté sumado ahí.

### Cambio de código: `experimentos/idiomas/geo_diffmean.py`

Hoy `last_hidden()` aplica todos los parches con `anchor="goal_all"` fijo. Cambio mínimo:

1. Aceptar un anchor por parche en `--patch`: `nombre=ruta[@anchor]`, con `goal_all` por defecto. Así las corridas existentes no cambian.
2. En `last_hidden(model, tokenizer, q, device, patch=None, anchor="goal_all")`, pasar `anchor` y `num_patch_positions=patch.shape[1]` a `apply_patch_first_n` (en `lm.py`, `header` parchea los últimos N tokens de `_assistant_role_slice` y `goal` los primeros N de la pregunta).
3. Generar randH3 con `make_random_patch.py --like <pos_h3_L>.pt --seed 0`, con la misma forma [1,3,d] y la misma norma.

### Vectores (ya existen)

- Shared: `algebra/runs/{v10,qwen3_v10}/alg_{fr,es,de}/lang_patch_best_train.pt`
- Question-3: `algebra/runs/{v10,qwen3_v10}/pos_q3_{fr,es,de}/lang_patch_best_train.pt` (anchor `goal`)
- Header-3: `algebra/runs/{v10,qwen3_v10}/pos_h3_{fr,es,de}/lang_patch_best_train.pt` (anchor `header`)
- Targets: `attributes/v10/targets_v8_{L}.csv` (Llama) y `attributes/qwen3/targets_v8_{L}.csv` (Qwen); verificar el nombre exacto en `attributes/qwen3`.

### Comando (por modelo y por idioma; ejemplo para Llama, francés)

```bash
cd experimentos/idiomas
L=fr; R=algebra/runs/v10; O=algebra/runs/geo_pos/llama; mkdir -p $O
python3 -u make_random_patch.py --like $R/pos_h3_$L/lang_patch_best_train.pt --seed 0 --out $O/randh3_$L.pt
python3 -u geo_diffmean.py --model "$MODEL" --device cuda:0 \
    --targets attributes/v10/targets_v8_$L.csv --lang $L --train_test_split 0.84 \
    --patch shared=$R/alg_$L/lang_patch_best_train.pt \
    --patch q3=$R/pos_q3_$L/lang_patch_best_train.pt@goal \
    --patch h3=$R/pos_h3_$L/lang_patch_best_train.pt@header \
    --patch randh3=$O/randh3_$L.pt@header \
    --out $O/geo_$L.json
```

Repetir para L = es, de y para Qwen (`R=algebra/runs/qwen3_v10`, targets de `attributes/qwen3`). Costo: solo forward passes (112 preguntas × 7 condiciones × 3 idiomas × 2 modelos), unos minutos de GPU.

### Chequeos antes de usar los resultados

- Las filas Shared ~ Native y Shared ~ Instruction tienen que reproducir la Tabla 16 actual (mismas capas: 7/14/21 en Llama, 9/18/27 en Qwen). Si no coinciden, algo cambió en el pipeline.
- El techo de ruido (diagonal split-half) de H3 y Q3 tiene que ser alto (≥ 0.9), como en las demás condiciones.
- Que randH3 ~ Native y randH3 ~ Instruction queden cerca del piso de random.

### Integración en el paper

- **Tabla 16:** agregar las filas H3 ~ Native, H3 ~ Instruction, randH3 ~ Instruction (y, opcionalmente, Q3 ~ Native y Q3 ~ Instruction). En el caption, mencionar el control randH3 y el caveat de que la condición Instruction agrega tokens.
- **4.4.2:** extender la frase de D4 con el resultado de Header-3. Plantilla, a completar con los números:
  > Header-3 shows the opposite pattern: its change is closer to that of the explicit instruction (X–Y) than to that of the native question (X–Y), while a random vector at the same positions is close to neither.
- **5.1:** si Question-3 sale cerca de Native, suma a "acting on the tokens of the question is what changes perception".
- **Limitations:** se mantiene la versión de D4 ("mainly behavioral…, only at the last token…").

---

## 7. Descartado (decisiones del autor, no volver a proponer)

- ❌ Sección de Related Work separada (decidido con el asesor; la literatura va en la intro y el background).
- ❌ Citar a Wendler et al. (2024) y Tang et al. (2024) (fuera de alcance).
- ❌ Semillas adicionales del parche.
- ❌ Experimento con el system prompt en otro idioma.
- ❌ Entrenar con targets sin corregir (se cubre con la frase de D3).
- ❌ IC en todas las celdas de todas las tablas.
