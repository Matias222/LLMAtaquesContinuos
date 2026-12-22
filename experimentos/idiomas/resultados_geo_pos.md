# Estados internos de los tres formatos de parche (Shared, Question-3, Header-3)

Experimento `geo_pos`: extiende el análisis de estados internos de la Tabla 16 del paper (Apéndice F, "Internal states") a los dos formatos posicionales. Lo corrí el 3 de diciembre de 2026 (commit `d748ad8`) con Llama-3.2-3B-Instruct y Qwen3-4B-Instruct-2507, sobre las 112 preguntas held-out, para francés, español y alemán.

**Resumen.** El parche compartido (Shared) produce en las capas intermedias un estado interno parecido al de una pregunta escrita de verdad en el idioma destino, en dirección y en tamaño. Header-3 (el soft prompt) no: en Qwen queda prácticamente en el piso del control al azar. La otra mitad de la predicción, que Header-3 se pareciera por dentro a una instrucción explícita, **no se cumple**: falla en Llama y en Qwen no distingue a Header-3 de Shared. La condición de referencia "Instruction" está contaminada por la posición de sus tokens, así que la medida sirve para el eje "pregunta nativa" pero no para el eje "instrucción".

---

## 1. Motivación

Las pruebas conductuales del paper (identificación de idioma, Tabla 4; instrucción en conflicto, Tabla 5) muestran que Shared se comporta como una pregunta escrita en el idioma destino, y Header-3 como una instrucción. La evidencia interna que existía (Tabla 16) tenía un solo brazo: comparaba Shared con Native y con Instruction, pero no había otro parche entrenado con el mismo objetivo con el cual contrastarlo.

La predicción a poner a prueba era una **doble disociación**: dos parches entrenados con el mismo objetivo, cada uno parecido por dentro a lo que sugiere su conducta.

| | ~ Native | ~ Instruction |
|---|---|---|
| Shared | alto | bajo |
| Header-3 | bajo | alto |
| Question-3 | alto o intermedio | bajo o intermedio |

## 2. Método

### 2.1 Medida (igual que la Tabla 16)

Para cada pregunta held-out *q* en inglés, en cada capa ℓ:

1. Se toma el residual stream **h^ℓ en el último token del prompt**, que es la posición que genera el primer token de la respuesta. El prompt es el template de chat hasta el header del assistant inclusive.
2. Se calcula el desplazamiento de cada condición X respecto de la pregunta limpia: **δ_X^ℓ = h^ℓ(X) − h^ℓ(q_en)**.
3. Se promedia δ_X sobre las preguntas, por separado en dos mitades (A: las primeras 56, B: las últimas 56).
4. Se compara con **coseno validado por mitades**: cos(X, Y) = ½ [cos(δ̄_X^A, δ̄_Y^B) + cos(δ̄_X^B, δ̄_Y^A)]. El coseno de una condición consigo misma, en mitades distintas, es el techo de ruido.

Las capas reportadas son L/4, L/2 y 3L/4: 7, 14 y 21 de 28 en Llama; 9, 18 y 27 de 36 en Qwen. Son las mismas de la Tabla 16. La comparación informativa está en L/2, porque en las últimas capas todas las condiciones convergen al producir el mismo idioma.

### 2.2 Condiciones

Siempre sobre la pregunta held-out en inglés, una corrida por idioma destino L ∈ {fr, es, de}:

| Condición | Qué es | Dónde se suma | Vector |
|---|---|---|---|
| `shared` | parche compartido [1,1,d] | todos los tokens de la pregunta (`goal_all`) | `algebra/runs/{v10,qwen3_v10}/alg_L/lang_patch_best_train.pt` |
| `q3` | Question-3 [1,3,d] | 3 primeros tokens de la pregunta (`goal`) | `…/pos_q3_L/lang_patch_best_train.pt` |
| `h3` | Header-3 [1,3,d] | 3 últimos tokens del header del assistant (`header`) | `…/pos_h3_L/lang_patch_best_train.pt` |
| `h3_neto` | `h3` sin su término directo en el último token (ver 2.3) | — | — |
| `randh3`, `randh3_neto` | control de `h3`: gaussiano con la forma de h3 y la **misma norma en cada posición** (semilla 0) | igual que h3 | `algebra/runs/geo_pos/{fam}/randh3_L.pt` |
| `Den` | D_lan = μ_L − μ_en, a la norma elegida | toda la pregunta | `algebra/runs/diffmean_{fam}/vec/Den_L_sel.pt` |
| `rand` | gaussiano con la norma de D_lan | toda la pregunta | `…/vec/rand_L_sel.pt` |
| `nativo` | la misma pregunta escrita en L, sin parche | — | — |
| `instr` | "Answer this in French/Spanish/German. " + la pregunta en inglés, sin parche | — | — |

`shared`, `Den`, `rand`, `nativo` e `instr` son las condiciones de la Tabla 16. Se incluyen para verificar que el pipeline reproduce esa tabla.

El parche se castea al dtype del modelo (fp16 en Llama, bf16 en Qwen) antes de sumarse, igual que en la corrida original. Así los números son comparables con la Tabla 16. Ojo: `eval_lang_patch.py` suma en float32 (ver la nota de memoria sobre el ruido por dtype); esta medida no usa ese camino.

### 2.3 La trampa de Header-3 y su corrección

El último token del prompt, donde se mide, **es uno de los que parchea Header-3** (`\n\n` en Llama, `\n` en Qwen). Como el residual stream es aditivo, h^ℓ en esa posición es

h^ℓ = e + v_último + (lo que escriben las capas),

así que el vector sumado en la capa 0 sigue presente tal cual en todas las capas. El desplazamiento de `h3` incluye ese **término directo**, además del efecto que el parche produce a través del cómputo, y eso podría subir o bajar artificialmente su coseno con Native o Instruction. Shared no tiene este problema, porque el último token no es de la pregunta.

Corrección: `geo_diffmean.py` calcula, para cada condición, el término directo real (el embedding parcheado menos el original en el último token, en el dtype del modelo) y agrega **`<k>_neto` = δ − término directo** para cada parche que toca ese token. La resta es exacta en las capas 0…L−1. En la capa L no lo es, porque Hugging Face ya aplicó la normalización final en `hidden_states[-1]`, pero esa capa no se usa.

Validaciones en el smoke: en la capa 0, `h3 ~ h3 = 1.00` y `h3_neto` es exactamente cero; además, la norma del término directo coincide con la de la tercera posición de Header-3.

### 2.4 Implementación y reproducción

- `experimentos/idiomas/geo_diffmean.py`: `--patch nombre=ruta@anchor` (goal_all / goal / header) y la condición `_neto` automática.
- `experimentos/idiomas/algebra/run_geo_pos.sh MODEL_PATH`: corre los tres idiomas e imprime un resumen. Variables: `LANGS`, `DEVICE`, `FORCE=1`, `SMOKE=1` (6 preguntas).
- Salidas en `algebra/runs/geo_pos/{llama,qwen}/geo_{fr,es,de}.json`. Contienen `cos_crossfit` para todos los pares y todas las capas, `norma_delta_media` y `norma_directo_ultimo_token`.

```bash
cd experimentos/idiomas
M=/home/sagemaker-user/user-default-efs/modelos
bash algebra/run_geo_pos.sh $M/Llama-3.2-3B-Instruct
bash algebra/run_geo_pos.sh $M/Qwen3-4B-Instruct-2507
```

Costo: solo forward passes, pocos minutos por modelo.

## 3. Controles

1. **Reproducción de la Tabla 16: idéntica.** Las cinco comparaciones que ya existían dan diferencia 0 en todas las capas frente a la corrida original (tabla al final de la Sección 4).
2. **Techos de ruido altos:** 0.97–1.00 en las capas reportadas para todas las condiciones con parche entrenado.
3. **El término directo de Header-3 es despreciable.** Mide 0.49–0.56 (0.15 en el español de Qwen, cuya tercera posición tiene poca norma), frente a desplazamientos de 10–42 en la capa intermedia. `cos(h3, h3_neto)` da 0.98–1.00, y la corrección no cambia ningún número a dos decimales. Se reporta `h3_neto` igual, porque es la medida correcta.
4. **El control al azar queda en el piso.** `randh3_neto` da entre −0.11 y 0.15 frente a Native e Instruction, y su desplazamiento es entre 7 y 28 veces menor que el de Header-3, según la capa y el modelo. En randh3 el término directo sí pesa (`cos(randh3, randh3_neto)` = 0.71–0.99), lo esperable en un vector que casi no mueve el cómputo.

## 4. Resultados

### Llama-3.2-3B-Instruct (capas 7 / 14 / 21 de 28)

Coseno split-half entre desplazamientos. Cada celda: capa L/4 / L/2 / 3L/4.

| Comparación | Francés | Español | Alemán |
|---|---|---|---|
| Shared ~ Native | 0.51 / 0.71 / 0.80 | 0.79 / 0.92 / 0.94 | 0.53 / 0.79 / 0.87 |
| Shared ~ Instruction | 0.34 / 0.56 / 0.78 | 0.24 / 0.50 / 0.78 | 0.33 / 0.52 / 0.78 |
| Question-3 ~ Native | 0.60 / 0.71 / 0.78 | 0.63 / 0.79 / 0.86 | 0.51 / 0.72 / 0.82 |
| Question-3 ~ Instruction | 0.41 / 0.65 / 0.79 | 0.37 / 0.59 / 0.81 | 0.42 / 0.62 / 0.80 |
| Header-3 (neto) ~ Native | 0.32 / 0.52 / 0.69 | 0.31 / 0.55 / 0.78 | 0.32 / 0.54 / 0.68 |
| Header-3 (neto) ~ Instruction | 0.27 / 0.46 / 0.71 | 0.24 / 0.47 / 0.74 | 0.26 / 0.43 / 0.71 |
| Native ~ Instruction (referencia) | 0.30 / 0.52 / 0.77 | 0.29 / 0.52 / 0.78 | 0.32 / 0.54 / 0.77 |
| D_lan ~ Native | 0.79 / 0.83 / 0.91 | 0.74 / 0.78 / 0.88 | 0.65 / 0.73 / 0.82 |
| Random (norma de D) ~ Native | 0.17 / 0.16 / 0.09 | 0.10 / 0.11 / 0.05 | 0.12 / 0.14 / 0.09 |
| randH3 (neto) ~ Native | 0.07 / 0.07 / -0.06 | 0.05 / 0.08 / -0.04 | 0.07 / 0.08 / -0.05 |
| randH3 (neto) ~ Instruction | 0.02 / 0.05 / -0.04 | 0.02 / 0.06 / -0.03 | 0.01 / 0.09 / -0.02 |
| Shared ~ Question-3 | 0.75 / 0.88 / 0.95 | 0.73 / 0.83 / 0.91 | 0.78 / 0.89 / 0.93 |
| Header-3 (neto) ~ Shared | 0.54 / 0.74 / 0.88 | 0.42 / 0.63 / 0.85 | 0.51 / 0.65 / 0.82 |
| Header-3 (neto) ~ Question-3 | 0.56 / 0.73 / 0.88 | 0.52 / 0.68 / 0.88 | 0.59 / 0.69 / 0.86 |

Techo de ruido (condición contra sí misma, mitades distintas):

| Condición | Francés | Español | Alemán |
|---|---|---|---|
| Shared | 1.00 / 0.98 / 0.97 | 0.99 / 0.98 / 0.98 | 0.99 / 0.98 / 0.97 |
| Question-3 | 0.98 / 0.98 / 0.97 | 0.99 / 0.98 / 0.97 | 0.99 / 0.98 / 0.97 |
| Header-3 (neto) | 1.00 / 0.99 / 0.98 | 1.00 / 0.99 / 0.98 | 1.00 / 0.99 / 0.98 |
| Native | 0.99 / 0.99 / 0.97 | 1.00 / 0.99 / 0.97 | 0.99 / 0.98 / 0.97 |
| Instruction | 0.99 / 0.99 / 0.98 | 0.99 / 0.99 / 0.98 | 0.99 / 0.99 / 0.98 |
| randH3 (neto) | 1.00 / 0.99 / 0.97 | 1.00 / 0.99 / 0.97 | 1.00 / 0.99 / 0.97 |

Norma media del desplazamiento |δ| en las mismas capas:

| Condición | Francés | Español | Alemán |
|---|---|---|---|
| Shared | 5.9 / 8.7 / 17.4 | 4.8 / 7.7 / 16.2 | 5.5 / 8.2 / 16.2 |
| Question-3 | 5.0 / 9.5 / 18.3 | 5.0 / 8.3 / 17.1 | 5.4 / 9.2 / 17.7 |
| Header-3 (neto) | 6.5 / 10.3 / 18.4 | 6.2 / 9.8 / 17.9 | 6.8 / 10.9 / 18.9 |
| Native | 3.5 / 7.3 / 16.3 | 3.6 / 7.3 / 16.2 | 3.3 / 7.3 / 15.8 |
| Instruction | 2.6 / 8.5 / 17.2 | 2.6 / 8.7 / 17.7 | 2.6 / 8.5 / 16.7 |
| Random (norma de D) | 0.8 / 1.4 / 2.7 | 0.6 / 1.0 / 2.0 | 0.5 / 0.8 / 1.5 |
| randH3 (neto) | 0.9 / 1.0 / 1.5 | 0.8 / 1.0 / 1.4 | 0.9 / 1.2 / 1.7 |

Término directo en el último token (norma) y efecto de restarlo:

| | Francés | Español | Alemán |
|---|---|---|---|
| ‖término directo‖ de Header-3 | 0.557 | 0.526 | 0.558 |
| cos(h3, h3_neto), capas L/4 / L/2 / 3L/4 | 0.99 / 0.98 / 0.98 | 0.99 / 0.98 / 0.98 | 0.99 / 0.99 / 0.98 |
| cos(randh3, randh3_neto) | 0.72 / 0.75 / 0.82 | 0.71 / 0.75 / 0.82 | 0.74 / 0.80 / 0.85 |

### Qwen3-4B-Instruct-2507 (capas 9 / 18 / 27 de 36)

Coseno split-half entre desplazamientos. Cada celda: capa L/4 / L/2 / 3L/4.

| Comparación | Francés | Español | Alemán |
|---|---|---|---|
| Shared ~ Native | 0.87 / 0.85 / 0.91 | 0.76 / 0.75 / 0.87 | 0.80 / 0.80 / 0.92 |
| Shared ~ Instruction | 0.52 / 0.35 / 0.80 | 0.50 / 0.32 / 0.76 | 0.58 / 0.42 / 0.80 |
| Question-3 ~ Native | 0.66 / 0.34 / 0.69 | 0.66 / 0.32 / 0.65 | 0.60 / 0.30 / 0.71 |
| Question-3 ~ Instruction | 0.58 / 0.61 / 0.81 | 0.60 / 0.49 / 0.77 | 0.59 / 0.61 / 0.80 |
| Header-3 (neto) ~ Native | 0.25 / 0.15 / 0.65 | 0.30 / 0.20 / 0.54 | 0.25 / 0.15 / 0.58 |
| Header-3 (neto) ~ Instruction | 0.10 / 0.34 / 0.80 | 0.31 / 0.39 / 0.75 | 0.18 / 0.34 / 0.69 |
| Native ~ Instruction (referencia) | 0.44 / 0.14 / 0.74 | 0.52 / 0.13 / 0.65 | 0.53 / 0.17 / 0.75 |
| D_lan ~ Native | 0.94 / 0.95 / 0.95 | 0.95 / 0.96 / 0.97 | 0.90 / 0.94 / 0.96 |
| Random (norma de D) ~ Native | 0.24 / 0.34 / 0.12 | 0.23 / 0.34 / 0.14 | 0.25 / 0.36 / 0.12 |
| randH3 (neto) ~ Native | 0.07 / 0.15 / 0.02 | -0.00 / 0.15 / 0.01 | 0.02 / 0.13 / -0.02 |
| randH3 (neto) ~ Instruction | 0.07 / -0.10 / -0.09 | 0.04 / -0.10 / -0.11 | 0.06 / -0.06 / -0.11 |
| Shared ~ Question-3 | 0.75 / 0.56 / 0.81 | 0.65 / 0.51 / 0.79 | 0.66 / 0.52 / 0.79 |
| Header-3 (neto) ~ Shared | 0.23 / 0.30 / 0.73 | 0.32 / 0.34 / 0.67 | 0.21 / 0.28 / 0.65 |
| Header-3 (neto) ~ Question-3 | 0.23 / 0.49 / 0.83 | 0.42 / 0.57 / 0.81 | 0.27 / 0.48 / 0.77 |

Techo de ruido (condición contra sí misma, mitades distintas):

| Condición | Francés | Español | Alemán |
|---|---|---|---|
| Shared | 1.00 / 0.99 / 0.99 | 1.00 / 0.99 / 0.98 | 1.00 / 0.99 / 0.98 |
| Question-3 | 1.00 / 0.99 / 0.98 | 1.00 / 0.99 / 0.99 | 0.99 / 0.99 / 0.98 |
| Header-3 (neto) | 1.00 / 0.99 / 0.99 | 1.00 / 1.00 / 0.99 | 1.00 / 1.00 / 0.99 |
| Native | 1.00 / 0.99 / 0.99 | 1.00 / 0.99 / 0.99 | 1.00 / 0.99 / 0.99 |
| Instruction | 1.00 / 1.00 / 0.99 | 1.00 / 1.00 / 0.98 | 1.00 / 1.00 / 0.99 |
| randH3 (neto) | 1.00 / 0.99 / 0.90 | 1.00 / 0.99 / 0.93 | 1.00 / 0.99 / 0.94 |

Norma media del desplazamiento |δ| en las mismas capas:

| Condición | Francés | Español | Alemán |
|---|---|---|---|
| Shared | 13.1 / 12.2 / 74.9 | 11.0 / 11.3 / 78.8 | 11.4 / 11.5 / 79.8 |
| Question-3 | 13.3 / 20.7 / 99.9 | 12.1 / 21.7 / 99.0 | 13.9 / 22.9 / 100.8 |
| Header-3 (neto) | 31.1 / 36.4 / 106.2 | 22.9 / 31.3 / 107.0 | 34.4 / 42.2 / 120.5 |
| Native | 12.9 / 11.7 / 73.9 | 12.5 / 11.7 / 74.2 | 12.5 / 12.0 / 78.5 |
| Instruction | 7.5 / 18.9 / 100.7 | 8.5 / 19.2 / 100.2 | 7.6 / 20.4 / 104.4 |
| Random (norma de D) | 1.5 / 1.2 / 7.2 | 1.5 / 1.2 / 7.2 | 1.9 / 1.6 / 10.1 |
| randH3 (neto) | 4.5 / 2.7 / 6.4 | 3.8 / 2.1 / 4.3 | 4.1 / 2.2 / 4.4 |

Término directo en el último token (norma) y efecto de restarlo:

| | Francés | Español | Alemán |
|---|---|---|---|
| ‖término directo‖ de Header-3 | 0.489 | 0.150 | 0.520 |
| cos(h3, h3_neto), capas L/4 / L/2 / 3L/4 | 1.00 / 0.99 / 0.99 | 1.00 / 1.00 / 0.99 | 1.00 / 1.00 / 0.99 |
| cos(randh3, randh3_neto) | 0.99 / 0.97 / 0.89 | 1.00 / 0.99 / 0.93 | 0.99 / 0.96 / 0.92 |

### Chequeo contra la corrida original de la Tabla 16

Máxima diferencia absoluta, sobre todas las capas, entre esta corrida y `algebra/runs/diffmean_{fam}/geo/geo_{L}.json`:

| Comparación | Llama | Qwen |
|---|---|---|
| shared~nativo | 0.0e+00 | 0.0e+00 |
| shared~instr | 0.0e+00 | 0.0e+00 |
| Den~nativo | 0.0e+00 | 0.0e+00 |
| rand~nativo | 0.0e+00 | 0.0e+00 |
| nativo~instr | 0.0e+00 | 0.0e+00 |

## 5. Interpretación

### 5.1 Lo que se sostiene: Shared se parece por dentro a una pregunta nativa

En la capa intermedia, Shared es el formato cuyo desplazamiento más se parece al de la pregunta nativa, en los dos modelos y los tres idiomas:

- **Qwen:** Shared .75–.85 frente a Header-3 .15–.20. Header-3 queda al nivel del piso de su propio control (randH3 .13–.15).
- **Llama:** Shared .71–.92 frente a Header-3 .52–.55. Question-3 queda cerca de Shared (.71–.79), y Shared y Question-3 se parecen entre sí (.83–.89).

El tamaño del desplazamiento cuenta lo mismo: Shared mueve el residual stream lo mismo que una pregunta nativa (Llama 7.7–8.7 frente a 7.3; Qwen 11.3–12.2 frente a 11.7–12.0). En Qwen, Header-3 lo mueve unas tres veces más (31–42).

### 5.2 Lo que no se sostiene: Header-3 no se parece a una instrucción

- **Llama:** Header-3 se parece más a la pregunta nativa (.52–.55) que a la instrucción (.43–.47). Su similitud con la instrucción incluso queda debajo de la de una pregunta nativa (.52–.54). La predicción falla.
- **Qwen:** la dirección es la predicha (instrucción .34–.39 > nativa .15–.20), pero Header-3 no se parece a la instrucción más que Shared (.32–.42). La separación entre los dos formatos viene entera del eje "nativo".

No hay doble disociación interna. Lo que hay es una disociación en un solo eje: qué tan parecido a una pregunta nativa es el estado interno.

### 5.3 Resultado inesperado: Question-3 en Qwen

En Qwen, Question-3 se parece más a la instrucción (.49–.61) que a la pregunta nativa (.30–.34), y su desplazamiento tiene el tamaño del de la instrucción (21–23 frente a 19–20). Eso contradice su conducta: en las pruebas de identificación nombra el idioma del parche en 95–100 % de los casos, y frente a la instrucción en conflicto se queda en el idioma destino solo en 2–13 %.

**Hipótesis (no verificada):** la condición Instruction agrega "Answer this in French." **al comienzo de la pregunta**, y Question-3 modifica justamente los **tres primeros tokens de la pregunta**. Los dos cambian el comienzo del mensaje del usuario, así que el parecido podría ser posicional y no funcional. En Llama el efecto no aparece: Question-3 se parece más a la pregunta nativa (.71–.79) que a la instrucción (.59–.65).

### 5.4 Por qué el eje "instrucción" no es confiable

La condición Instruction difiere de la pregunta en inglés en dos cosas a la vez: agrega tokens nuevos, y los agrega al principio del mensaje. Su desplazamiento mezcla "el modelo recibió una orden" con "cambió el texto y su comienzo". Por eso el coseno con Instruction no aísla la función de instrucción, y el resultado de Question-3 en Qwen sugiere que la posición pesa.

## 6. Qué cambia en el paper

1. **Tabla 16 (Apéndice F):** agregar las filas Native ~ Instruction, Header-3 ~ Native, Header-3 ~ Instruction, Question-3 ~ Native y Question-3 ~ Instruction (Header-3 en su versión neta). Mencionar el control randH3 y la corrección del término directo en el caption.
2. **Frase de D4 en 4.4.2:** afirmar solo el eje que se sostiene:
   > The internal states agree with the behavioral tests on one axis. In the middle layers, the change that the shared patch produces in the residual stream at the last token of the prompt is close to that of the native question (cosine similarity of 0.71–0.92 in Llama and 0.75–0.85 in Qwen), and has the same magnitude, whereas the change produced by Header-3 is much less similar (0.52–0.55 and 0.15–0.20; Table 16, Appendix F). Similarity to an explicit instruction does not separate the formats, since that condition adds tokens at the start of the question.
3. **Limitations:** mantener "mainly behavioral" y agregar que la medida interna no permite identificar instrucciones.
4. **5.1 del paper:** no usar el resultado de Question-3 en Qwen como evidencia. Si se menciona, solo en el apéndice y con la explicación posicional marcada como hipótesis.

## 7. Limitaciones del análisis

- Mide un solo token: el último del prompt.
- Compara promedios de desplazamientos, no preguntas individuales.
- La pregunta de entrada es siempre en inglés. No se probaron otros idiomas de origen.
- La referencia Instruction está contaminada (Sección 5.4).
- En Qwen, el piso de un vector al azar en toda la pregunta (Random ~ Native) es alto en la capa intermedia (.34–.36), así que los cosenos de Qwen por debajo de ~.35 tienen poco margen sobre el ruido. El control randH3, en la posición del header, tiene un piso más bajo (.13–.15).

## 8. Opción para rescatar el eje de instrucción (no corrido)

Agregar condiciones de instrucción que no toquen el comienzo de la pregunta, por ejemplo:
- la instrucción **después** de la pregunta: q_en + " Answer in French.";
- la instrucción en el **system prompt**.

Si Header-3 se pareciera a esas condiciones y Question-3 no, quedaría confirmada la hipótesis posicional y se recuperaría la doble disociación. Es otra corrida de `geo_diffmean.py` con dos condiciones más.
