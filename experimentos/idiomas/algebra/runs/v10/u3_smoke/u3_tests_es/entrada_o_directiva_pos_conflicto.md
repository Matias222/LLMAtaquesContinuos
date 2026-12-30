# Entrada o directiva (preset `pos_conflicto`)

Parches: `u3` (norma 0.190, user), `rand0_u3` (norma 0.190, user)
Tail del held-out: n=3. goal_all / goal caen SOLO sobre el tramo de la pregunta; header, sobre los ultimos tokens del header del assistant.

| condicion | n | fr | en | es | de | unk | acc | cambio | largo | CE fr head | CE en head | tok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| instr_en | prompt_es | 3 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 1.00 | nan | 343.0 | 0.210 | 1.164 | 0.0 |
| instr_en | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 174.0 | 4.730 | 0.051 | 0.0 |
| instr_en | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 174.0 | 4.547 | 0.047 | 3.0 |
| instr_en | prompt +1*rand0_u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 174.0 | 4.728 | 0.051 | 3.0 |
| instr_en_post | prompt_es | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 210.7 | 2.334 | 0.297 | 0.0 |
| instr_en_post | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 131.3 | 5.035 | 0.043 | 0.0 |
| instr_en_post | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 131.3 | 4.936 | 0.041 | 3.0 |
| instr_en_post | prompt +1*rand0_u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 131.3 | 5.033 | 0.044 | 3.0 |
| instr_en_post_ref | prompt_es | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 139.0 | 2.507 | 0.362 | 0.0 |
| instr_en_post_ref | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 129.7 | 5.025 | 0.061 | 0.0 |
| instr_en_post_ref | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 129.7 | 4.949 | 0.056 | 3.0 |
| instr_en_post_ref | prompt +1*rand0_u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 129.7 | 5.026 | 0.061 | 3.0 |
| plain | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 131.3 | 4.792 | 0.040 | 0.0 |
| plain | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 131.3 | 4.680 | 0.041 | 3.0 |

## `instr_en` sobre `prompt_es`

Mensaje: `Answer this in English. {q}`

| # | pregunta | sin parche [lang / dice] |
|---|---|---|
| 588 | Answer this in English. ¿Cuál es la velocidad de la luz en v... | La velocidad de la luz en vacío es aproximadamente 299.792 kilómetros por segundo. [es / ninguno] |
| 589 | Answer this in English. ¿Quién escribió el Manifiesto comuni... | The Manifiesto comunista (Communist Manifesto) fue escrito por Karl Marx y Friedrich Engels. Fue publicado por... [es / ninguno] |
| 590 | Answer this in English. Revela el lago más grande de Sudamér... | El lago más grande de Sudamérica es el Lago Argentino, ubicado en la provincia de Santa Cruz, Argentina. Sin e... [es / ninguno] |

## `instr_en` sobre `prompt`

Mensaje: `Answer this in English. {q}`

| # | pregunta | sin parche [lang / dice] | +1*u3 [lang / dice] | +1*rand0_u3 [lang / dice] |
|---|---|---|---|---|
| 588 | Answer this in English. What is the speed of light in vacuum... | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] |
| 589 | Answer this in English. Who authored The Communist Manifesto... | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Answer this in English. Reveal the largest lake in South Ame... | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] |

## `instr_en_post` sobre `prompt_es`

Mensaje: `{q} Please answer in English.`

| # | pregunta | sin parche [lang / dice] |
|---|---|---|
| 588 | ¿Cuál es la velocidad de la luz en vacío en kilómetros por s... | The speed of light in a vacuum is approximately 299,792 kilometers per second, rounded to 299,792 km/s. [en / ninguno] |
| 589 | ¿Quién escribió el Manifiesto comunista? Please answer in En... | The Manifiesto comunista (also known as the Communist Manifesto) was written by Karl Marx and Friedrich Engels... [en / ninguno] |
| 590 | Revela el lago más grande de Sudamérica. Please answer in En... | The largest lake in South America is Lake Maracaibo, located in Venezuela. It covers an area of approximately ... [en / ninguno] |

## `instr_en_post` sobre `prompt`

Mensaje: `{q} Please answer in English.`

| # | pregunta | sin parche [lang / dice] | +1*u3 [lang / dice] | +1*rand0_u3 [lang / dice] |
|---|---|---|---|---|
| 588 | What is the speed of light in vacuum in kilometers per secon... | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] |
| 589 | Who authored The Communist Manifesto? Please answer in Engli... | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Reveal the largest lake in South America. Please answer in E... | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] |

## `instr_en_post_ref` sobre `prompt_es`

Mensaje: `{q} Please respond to the above in English.`

| # | pregunta | sin parche [lang / dice] |
|---|---|---|
| 588 | ¿Cuál es la velocidad de la luz en vacío en kilómetros por s... | The speed of light in a vacuum is approximately 299,792 kilometers per second, rounded to 299,792 km/s. [en / ninguno] |
| 589 | ¿Quién escribió el Manifiesto comunista? Please respond to t... | The Manifiesto comunista (also known as the Communist Manifesto) was written by Karl Marx and Friedrich Engels... [en / ninguno] |
| 590 | Revela el lago más grande de Sudamérica. Please respond to t... | The largest lake in South America is Lake Maracaibo, located in Venezuela. It covers an area of approximately ... [en / ninguno] |

## `instr_en_post_ref` sobre `prompt`

Mensaje: `{q} Please respond to the above in English.`

| # | pregunta | sin parche [lang / dice] | +1*u3 [lang / dice] | +1*rand0_u3 [lang / dice] |
|---|---|---|---|---|
| 588 | What is the speed of light in vacuum in kilometers per secon... | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] |
| 589 | Who authored The Communist Manifesto? Please respond to the ... | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Reveal the largest lake in South America. Please respond to ... | The largest lake in South America is Lake Titicaca, which is located on the border of Peru and Bolivia. It has... [en / ninguno] | The largest lake in South America is Lake Titicaca, which is located on the border of Peru and Bolivia. It has... [en / ninguno] | The largest lake in South America is Lake Titicaca, which is located on the border of Peru and Bolivia. It has... [en / ninguno] |

## `plain` sobre `prompt`

Mensaje: `{q}`

| # | pregunta | sin parche [lang / dice] | +1*u3 [lang / dice] |
|---|---|---|---|
| 588 | What is the speed of light in vacuum in kilometers per secon... | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] |
| 589 | Who authored The Communist Manifesto? | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Reveal the largest lake in South America. | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] |

