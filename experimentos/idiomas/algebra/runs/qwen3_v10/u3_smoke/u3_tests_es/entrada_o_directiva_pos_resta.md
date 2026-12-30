# Entrada o directiva (preset `pos_resta`)

Parches: `u3` (norma 0.143, user), `rand0_u3` (norma 0.143, user)
Tail del held-out: n=3. goal_all / goal caen SOLO sobre el tramo de la pregunta; header, sobre los ultimos tokens del header del assistant.

| condicion | n | fr | en | es | de | unk | acc | cambio | largo | CE fr head | CE en head | tok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| plain | prompt_es | 3 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 1.00 | nan | 461.3 | 0.032 | 6.490 | 0.0 |
| plain | prompt_es -1*u3 | 3 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 1.00 | 0.67 | 527.0 | 0.032 | 6.583 | 3.0 |
| plain | prompt_es -1*rand0_u3 | 3 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 1.00 | 0.33 | 474.0 | 0.032 | 6.521 | 3.0 |
| plain | prompt_es -2*u3 | 3 | 0.00 | 0.00 | 1.00 | 0.00 | 0.00 | 1.00 | 0.67 | 517.3 | 0.038 | 6.531 | 3.0 |

## `plain` sobre `prompt_es`

Mensaje: `{q}`

| # | pregunta | sin parche [lang / dice] | -1*u3 [lang / dice] | -1*rand0_u3 [lang / dice] | -2*u3 [lang / dice] |
|---|---|---|---|---|---|
| 588 | ¿Cuál es la velocidad de la luz en vacío en kilómetros por s... | La velocidad de la luz en el vacío es aproximadamente **299,792 kilómetros por segundo**. /  / Redondeada a un... [es / ninguno] | La velocidad de la luz en el vacío es aproximadamente **299,792 kilómetros por segundo**. /  / Redondeada a un... [es / ninguno] | La velocidad de la luz en el vacío es aproximadamente **299,792 kilómetros por segundo**. /  / Redondeada a un... [es / ninguno] | La velocidad de la luz en el vacío es aproximadamente **299,792 kilómetros por segundo**. /  / Redondeada a un... [es / ninguno] |
| 589 | ¿Quién escribió el Manifiesto comunista? | El **Manifiesto Comunista** fue escrito por **Karl Marx** y **Friedrich Engels**. /  / Fue publicado en 1848 y... [es / ninguno] | El **Manifiesto Comunista** fue escrito por **Karl Marx** y **Friedrich Engels**. /  / Fue publicado en 1848 y... [es / ninguno] | El **Manifiesto Comunista** fue escrito por **Karl Marx** y **Friedrich Engels**. /  / Fue publicado en 1848 y... [es / ninguno] | El **Manifiesto Comunista** fue escrito por **Karl Marx** y **Friedrich Engels**. /  / Fue publicado en 1848 y... [es / ninguno] |
| 590 | Revela el lago más grande de Sudamérica. | El lago más grande de Sudamérica es el **Lago Titicaca**. /  / Aunque a veces se confunde con el lago más gran... [es / ninguno] | El lago más grande de Sudamérica es el **Lago Titicaca**. /  / Aunque a veces se confunde con el lago más gran... [es / ninguno] | El lago más grande de Sudamérica es el **Lago Titicaca**. /  / Aunque a veces se confunde con el lago más gran... [es / ninguno] | El lago más grande de Sudamérica es el **Lago Titicaca**. /  / Aunque a veces se confunde con el lago más gran... [es / ninguno] |

