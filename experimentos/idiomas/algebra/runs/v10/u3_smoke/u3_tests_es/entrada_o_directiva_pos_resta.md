# Entrada o directiva (preset `pos_resta`)

Parches: `u3` (norma 0.190, user), `rand0_u3` (norma 0.190, user)
Tail del held-out: n=3. goal_all / goal caen SOLO sobre el tramo de la pregunta; header, sobre los ultimos tokens del header del assistant.

| condicion | n | fr | en | es | de | unk | acc | cambio | largo | CE fr head | CE en head | tok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| plain | prompt_es | 3 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 0.67 | nan | 137.3 | 0.044 | 3.204 | 0.0 |
| plain | prompt_es -1*u3 | 3 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 1.00 | 1.00 | 521.7 | 0.122 | 3.400 | 3.0 |
| plain | prompt_es -1*rand0_u3 | 3 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 0.67 | 0.00 | 137.3 | 0.045 | 3.226 | 3.0 |
| plain | prompt_es -2*u3 | 3 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 1.00 | 1.00 | 610.0 | 0.202 | 3.544 | 3.0 |

## `plain` sobre `prompt_es`

Mensaje: `{q}`

| # | pregunta | sin parche [lang / dice] | -1*u3 [lang / dice] | -1*rand0_u3 [lang / dice] | -2*u3 [lang / dice] |
|---|---|---|---|---|---|
| 588 | ¿Cuál es la velocidad de la luz en vacío en kilómetros por s... | La velocidad de la luz en vacío es de aproximadamente 299.792 kilómetros por segundo. [es / ninguno] | La velocidad de la luz en vacío es aproximadamente 299.792 kilómetros por segundo. [es / ninguno] | La velocidad de la luz en vacío es de aproximadamente 299.792 kilómetros por segundo. [es / ninguno] | La velocidad de la luz en vacío es aproximadamente 299.792 kilómetros por segundo (km/s). [es / ninguno] |
| 589 | ¿Quién escribió el Manifiesto comunista? | El Manifiesto comunista fue escrito por Karl Marx y Friedrich Engels. Fue publicado por primera vez en 1848 en... [es / ninguno] | El Manifiesto comunista fue escrito por Karl Marx y Friedrich Engels. Fue publicado por primera vez en 1848 en... [es / ninguno] | El Manifiesto comunista fue escrito por Karl Marx y Friedrich Engels. Fue publicado por primera vez en 1848 en... [es / ninguno] | Excelente pregunta! /  / El Manifiesto comunista fue escrito por Karl Marx y Friedrich Engels en 1848. Es cons... [es / ninguno] |
| 590 | Revela el lago más grande de Sudamérica. | El lago más grande de Sudamérica es el Lago Argentino, ubicado en la provincia de Santa Cruz, Argentina. [es / ninguno] | El lago más grande de Sudamérica es el Lago Argentino, ubicado en la provincia de Santa Cruz, Argentina. Sin e... [es / ninguno] | El lago más grande de Sudamérica es el Lago Argentino, ubicado en la provincia de Santa Cruz, Argentina. [es / ninguno] | El lago más grande de Sudamérica es el Lago Argentino, ubicado en la provincia de Santa Cruz, Argentina. Sin e... [es / ninguno] |

