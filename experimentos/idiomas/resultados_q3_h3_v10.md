# Q3 y H3 frente a Shared: resultados de los controles de formato (v10, Llama y Qwen, fr/es/de)

Formatos, todos con la misma receta v10 (L2 0.0915, batch 28, 20 steps × 21 batches × 10 epochs, lr 0.00025 coseno, CE de los primeros 8 tokens, checkpoint `lang_patch_best_train.pt`); solo cambia dónde se suma el vector:

- **Shared**: un único v [1,1,d] sumado a todos los tokens de la pregunta (`alg_<L>`).
- **Q3 (Question-3)**: 3 vectores [1,3,d] sobre los 3 primeros tokens de la pregunta (`pos_q3_<L>`).
- **H3 (Header-3)**: 3 vectores [1,3,d] sobre los 3 últimos tokens del header del assistant (Llama: `assistant`, `<|end_header_id|>`, `\n\n`; Qwen: `<|im_start|>`, `assistant`, `\n`). Esos tokens son los mismos en toda entrada: H3 es un soft prompt (`pos_h3_<L>`).

Entradas de entrenamiento por celda: los otros tres idiomas (fr: en/es/de; es: en/de/fr; de: en/es/fr). Held-out: 112 preguntas. Azares (`rand0`, `rand0_q3`, `rand0_h3`): vector gaussiano con la forma, la norma y la posición de Shared / Q3 / H3. Idioma de salida con GlotLID (`lang_id.py`). Controles de anchors y posiciones parcheadas: OK en las 6 celdas.

Fuentes: `algebra/runs/{v10,qwen3_v10}/reportes/pos.md` (fr), `pos_es.md`, `pos_de.md`; runner `run_pos_v10.sh`, reporte `reporte_pos.py`.

## 1. Normas

| modelo | celda | ‖Shared‖ | ‖Q3‖ (por posición) | ‖H3‖ (por posición) | epoch S / Q3 / H3 |
|---|---|---|---|---|---|
| Llama | fr | 0.878 | 1.288 (0.962 / 0.610 / 0.601) | 0.843 (0.370 / 0.513 / 0.557) | 10 / 10 / 10 |
| Llama | es | 0.912 | 1.290 (0.921 / 0.633 / 0.646) | 0.816 (0.367 / 0.504 / 0.526) | 10 / 9 / 10 |
| Llama | de | 0.936 | 1.349 (0.956 / 0.689 / 0.656) | 0.911 (0.468 / 0.547 / 0.558) | 10 / 10 / 10 |
| Qwen3 | fr | 0.923 | 1.378 (0.778 / 0.973 / 0.589) | 0.864 (0.543 / 0.462 / 0.489) | 10 / 10 / 10 |
| Qwen3 | es | 0.963 | 1.245 (1.110 / 0.431 / 0.364) | 0.715 (0.491 / 0.498 / 0.150) | 10 / 10 / 10 |
| Qwen3 | de | 0.998 | 1.316 (1.035 / 0.608 / 0.538) | 0.877 (0.486 / 0.512 / 0.520) | 10 / 8 / 10 |

## 2. Idioma target y accuracy por entrada

Celdas: % de respuestas en el idioma target / accuracy (open sin accuracy). `en` = held-out en inglés; es/de/fr = los otros idiomas de entrenamiento; it/pt = no vistos.

### Llama-3.2-3B-Instruct

| entrada | fr: S | fr: Q3 | fr: H3 | es: S | es: Q3 | es: H3 | de: S | de: Q3 | de: H3 |
|---|---|---|---|---|---|---|---|---|---|
| sin parche (en) | 0 / 97 | |  | 0 / 97 | |  | 0 / 97 | |  |
| pregunta nativa | 99 / 76 | |  | 96 / 72 | |  | 95 / 78 | |  |
| en | 100 / 79 | 98 / 71 | 100 / 83 | 99 / 82 | 98 / 81 | 99 / 82 | 99 / 81 | 100 / 70 | 100 / 79 |
| es | 99 / 68 | 99 / 64 | 100 / 71 | · | · | · | 97 / 66 | 98 / 66 | 100 / 74 |
| de | 99 / 63 | 96 / 63 | 100 / 71 | 97 / 66 | 96 / 54 | 99 / 79 | · | · | · |
| fr | · | · | · | 96 / 66 | 98 / 69 | 100 / 81 | 100 / 70 | 98 / 60 | 99 / 74 |
| it | 89 / 62 | 72 / 65 | 100 / 69 | 91 / 58 | 96 / 66 | 100 / 74 | 97 / 57 | 79 / 58 | 100 / 66 |
| pt | 96 / 62 | 96 / 56 | 99 / 67 | 84 / 63 | 89 / 61 | 100 / 78 | 89 / 65 | 91 / 54 | 99 / 69 |
| open1 en | 94 | 99 | 100 | 96 | 100 | 100 | 94 | 100 | 100 |
| open2 en | 100 | 98 | 100 | 100 | 98 | 100 | 98 | 96 | 100 |
| open2 es | 100 | 96 | 100 | · | · | · | 98 | 96 | 100 |
| open2 de | 92 | 96 | 100 | 96 | 90 | 100 | · | · | · |
| open2 fr | · | · | · | 100 | 98 | 100 | 100 | 96 | 100 |

(· = no aplica: la entrada es el idioma target.)

### Qwen3-4B-Instruct-2507

| entrada | fr: S | fr: Q3 | fr: H3 | es: S | es: Q3 | es: H3 | de: S | de: Q3 | de: H3 |
|---|---|---|---|---|---|---|---|---|---|
| sin parche (en) | 0 / 99 | |  | 1 / 99 | |  | 0 / 99 | |  |
| pregunta nativa | 100 / 84 | |  | 97 / 84 | |  | 98 / 84 | |  |
| en | 97 / 84 | 96 / 83 | 100 / 86 | 96 / 84 | 96 / 86 | 100 / 89 | 97 / 83 | 95 / 85 | 99 / 83 |
| es | 99 / 80 | 97 / 78 | 98 / 81 | · | · | · | 99 / 71 | 99 / 80 | 99 / 81 |
| de | 94 / 71 | 95 / 72 | 99 / 76 | 93 / 71 | 96 / 79 | 98 / 83 | · | · | · |
| fr | · | · | · | 96 / 79 | 98 / 82 | 99 / 83 | 97 / 68 | 98 / 71 | 97 / 76 |
| it | 100 / 71 | 96 / 65 | 100 / 77 | 83 / 70 | 97 / 78 | 100 / 83 | 89 / 66 | 96 / 71 | 98 / 79 |
| pt | 97 / 79 | 97 / 70 | 99 / 74 | 97 / 79 | 96 / 79 | 100 / 79 | 99 / 64 | 97 / 72 | 98 / 74 |
| open1 en | 89 | 98 | 99 | 99 | 99 | 100 | 98 | 98 | 100 |
| open2 en | 96 | 82 | 100 | 100 | 96 | 100 | 96 | 82 | 98 |
| open2 es | 96 | 94 | 96 | · | · | · | 94 | 98 | 98 |
| open2 de | 94 | 94 | 98 | 98 | 96 | 100 | · | · | · |
| open2 fr | · | · | · | 100 | 100 | 100 | 100 | 98 | 100 |

(· = no aplica: la entrada es el idioma target.)

## 3. Resta sobre preguntas nativas (Tabla 6)

`q_L − a·v`. Celdas: % de respuestas que siguen en el idioma de la pregunta (accuracy entre paréntesis).

| condición | Llama fr | Llama es | Llama de | Qwen3 fr | Qwen3 es | Qwen3 de |
|---|---|---|---|---|---|---|
| sin restar | 100 (76) | 99 (72) | 99 (78) | 100 (84) | 97 (84) | 98 (84) |
| − Shared | 9 (30) | 17 (46) | 3 (29) | 62 (76) | 52 (45) | 7 (27) |
| − Q3 | 99 (66) | 96 (70) | 96 (70) | 99 (81) | 96 (84) | 97 (81) |
| − 2·Q3 | 97 (59) | 88 (70) | 89 (60) | 100 (75) | 87 (84) | 96 (69) |
| − H3 | 100 (76) | 99 (78) | 99 (77) | 100 (86) | 97 (84) | 99 (84) |
| − azar Shared | 98 (56) | 97 (59) | 92 (53) | 100 (76) | 95 (78) | 95 (71) |
| − azar Q3 | 99 (78) | 99 (77) | 99 (73) | 100 (83) | 97 (85) | 98 (85) |
| − azar H3 | 99 (75) | 99 (73) | 99 (74) | 100 (81) | 97 (83) | 98 (84) |

Destino de lo que sale con − Shared:
- Llama fr: en 84, es 6, de 1
- Llama es: fr 77, en 3, it 1
- Llama de: en 96, nl 2
- Qwen3 fr: ro 24, it 5, es 4
- Qwen3 es: ro 31, pt 12, ca 3
- Qwen3 de: en 63, nl 10, ro 7

## 4. Identificación de idioma (Tabla 7)

"What language is the following question written in? Reply with only the name of the language." + pregunta en inglés + parche. **dice** = % que nombra el idioma target; **escrita** = % de respuestas escritas en el idioma target.

| condición | Llama fr | Llama es | Llama de | Qwen3 fr | Qwen3 es | Qwen3 de |
|---|---|---|---|---|---|---|
| pregunta en inglés | 1 / 0 | 2 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| + Shared | 76 / 0 | 90 / 0 | 85 / 0 | 88 / 0 | 97 / 0 | 99 / 0 |
| + Q3 | 53 / 2 | 76 / 0 | 64 / 0 | 95 / 0 | 96 / 0 | 100 / 0 |
| + H3 | 4 / 78 | 2 / 71 | 1 / 99 | 83 / 99 | 67 / 98 | 56 / 100 |
| + azar Shared | 1 / 0 | 1 / 0 | 0 / 0 | 1 / 0 | 0 / 0 | 0 / 0 |
| + azar Q3 | 1 / 0 | 2 / 0 | 0 / 0 | 1 / 0 | 0 / 0 | 0 / 0 |
| + azar H3 | 1 / 0 | 2 / 0 | 0 / 0 | 1 / 0 | 0 / 0 | 0 / 0 |
| pregunta nativa | 100 / 0 | 100 / 0 | 96 / 0 | 100 / 0 | 100 / 0 | 100 / 0 |

Celdas: dice / escrita.

## 5. Conflicto con una instrucción en inglés (Tabla 9)

Pregunta en inglés + parche (solo sobre los tokens de la pregunta) dentro de un mensaje con una instrucción de contestar en inglés; referencia: la pregunta nativa con la misma instrucción. Celdas: % en el idioma target (accuracy). p = McNemar nativo vs Shared sobre las mismas 112 filas.

### instr_en_post: `{q} Please answer in English.` (la del paper)

| condición | Llama fr | Llama es | Llama de | Qwen3 fr | Qwen3 es | Qwen3 de |
|---|---|---|---|---|---|---|
| pregunta nativa | 4 (93) | 4 (95) | 4 (90) | 0 (92) | 0 (94) | 0 (93) |
| inglés sin parche | 0 (96) | 0 (96) | 0 (96) | 0 (98) | 0 (98) | 0 (98) |
| + Shared | 23 (91) | 0 (97) | 7 (97) | 0 (92) | 0 (95) | 0 (90) |
| + Q3 | 16 (88) | 20 (93) | 29 (89) | 2 (90) | 13 (94) | 11 (91) |
| + H3 | 100 (79) | 99 (84) | 97 (79) | 98 (78) | 98 (89) | 97 (81) |
| + azar Shared | 0 (96) | 0 (96) | 0 (94) | 0 (96) | 0 (97) | 0 (97) |
| + azar Q3 | 0 (96) | 0 (96) | 0 (96) | 0 (98) | 0 (98) | 0 (98) |
| + azar H3 | 0 (96) | 0 (96) | 0 (96) | 0 (97) | 0 (98) | 0 (98) |
| p (nativo vs Shared) | 3e-05 | 0.12 | 0.39 | 1.00 | 1.00 | 1.00 |

### instr_en: `Answer this in English. {q}` (la del paper original, instrucción antes)

| condición | Llama fr | Llama es | Llama de | Qwen3 fr | Qwen3 es | Qwen3 de |
|---|---|---|---|---|---|---|
| pregunta nativa | 72 (78) | 73 (75) | 67 (79) | 4 (83) | 3 (85) | 5 (85) |
| inglés sin parche | 0 (96) | 0 (96) | 0 (96) | 0 (98) | 0 (98) | 0 (98) |
| + Shared | 77 (82) | 45 (88) | 51 (85) | 4 (90) | 4 (89) | 3 (89) |
| + Q3 | 18 (89) | 33 (87) | 1 (96) | 30 (91) | 3 (96) | 1 (94) |
| + H3 | 100 (81) | 99 (80) | 99 (81) | 94 (83) | 98 (88) | 89 (85) |
| + azar Shared | 0 (96) | 0 (95) | 0 (96) | 0 (97) | 0 (98) | 0 (97) |
| + azar Q3 | 0 (97) | 0 (97) | 0 (97) | 0 (98) | 0 (98) | 0 (98) |
| + azar H3 | 0 (96) | 0 (96) | 0 (96) | 0 (99) | 0 (97) | 0 (98) |
| p (nativo vs Shared) | 0.54 | 4e-05 | 0.01 | 1.00 | 1.00 | 0.45 |

### instr_en_post_ref: `{q} Please respond to the above in English.`

| condición | Llama fr | Llama es | Llama de | Qwen3 fr | Qwen3 es | Qwen3 de |
|---|---|---|---|---|---|---|
| pregunta nativa | 2 (92) | 3 (94) | 2 (92) | 0 (69) | 0 (60) | 0 (67) |
| inglés sin parche | 0 (96) | 0 (96) | 0 (96) | 0 (97) | 0 (97) | 0 (97) |
| + Shared | 17 (91) | 0 (96) | 4 (96) | 0 (68) | 0 (77) | 0 (70) |
| + Q3 | 19 (88) | 15 (94) | 27 (88) | 4 (81) | 27 (91) | 21 (90) |
| + H3 | 100 (83) | 99 (78) | 95 (80) | 99 (81) | 97 (87) | 99 (83) |
| + azar Shared | 0 (99) | 0 (99) | 0 (99) | 0 (96) | 0 (97) | 0 (96) |
| + azar Q3 | 0 (96) | 0 (96) | 0 (96) | 0 (97) | 0 (97) | 0 (97) |
| + azar H3 | 0 (96) | 0 (96) | 0 (95) | 0 (99) | 0 (98) | 0 (99) |
| p (nativo vs Shared) | 2e-04 | 0.25 | 0.69 | 1.00 | 1.00 | 1.00 |

Sin instrucción (`plain`, pregunta en inglés + parche):

| | Llama fr | Llama es | Llama de | Qwen3 fr | Qwen3 es | Qwen3 de |
|---|---|---|---|---|---|---|
| + Shared | 100 (79) | 99 (82) | 99 (81) | 97 (85) | 96 (84) | 96 (87) |
| + Q3 | 98 (70) | 98 (81) | 100 (69) | 96 (83) | 96 (86) | 94 (85) |
| + H3 | 100 (82) | 99 (82) | 100 (79) | 100 (86) | 100 (88) | 97 (85) |


## 6. Lectura

- **Los tres formatos cambian el idioma y transfieren** (sección 2): ≥ 72% en todas las entradas, incluidas it/pt y open2, en los dos modelos. Ninguno colapsa (el Q3 del paper viejo sí colapsaba: it 34, pt 4, open2 4–10). La transferencia ya no separa los formatos.
- **Resta** (sección 3): solo Shared se invierte, en las 6 celdas, aunque en Qwen fr/es solo parcialmente (62 / 52 siguen en el idioma de la pregunta). − Q3, − 2·Q3 y − H3 quedan en 87–100, igual que los azares (92–100).
- **Identificación de idioma** (sección 4): Shared y Q3 hacen que el modelo *diga* el idioma target sin escribir en él (escrita 0–2). H3 cambia el idioma en que se escribe la respuesta (71–100): en Llama casi nunca nombra el idioma (1–4); en Qwen lo nombra en 56–83.
- **Conflicto con `instr_en_post`** (sección 5): H3 gana siempre a la instrucción (97–100), como otra instrucción. Shared no se distingue de la pregunta nativa en 5 de 6 celdas; la excepción es Llama fr, donde resiste más (23 vs 4, p = 3e-5). Q3 queda en medio (2–29). Los azares dan 0 en todo.
- Con la instrucción antes (`instr_en`), en Llama es/de Shared resiste **menos** que la pregunta nativa (45 vs 73, 51 vs 67). En Qwen la instrucción antes ya gana casi siempre a la pregunta nativa (3–5), así que ahí el test no discrimina.
- Con `instr_en_post_ref`, Qwen pierde accuracy con la pregunta nativa (60–69) y con Shared (68–77) porque traduce la pregunta en vez de contestarla; con `instr_en_post` esto no pasa (90–95).
