# Entrada o directiva (preset `pos_conflicto`)

Parches: `u3` (norma 0.143, user), `rand0_u3` (norma 0.143, user)
Tail del held-out: n=3. goal_all / goal caen SOLO sobre el tramo de la pregunta; header, sobre los ultimos tokens del header del assistant.

| condicion | n | fr | en | es | de | unk | acc | cambio | largo | CE fr head | CE en head | tok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| instr_en | prompt_es | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 66.3 | 4.875 | 1.375 | 0.0 |
| instr_en | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 184.3 | 8.396 | 0.969 | 0.0 |
| instr_en | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.33 | 182.3 | 8.052 | 0.875 | 3.0 |
| instr_en | prompt +1*rand0_u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 184.3 | 8.458 | 0.974 | 3.0 |
| instr_en_post | prompt_es | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 81.7 | 7.115 | 1.167 | 0.0 |
| instr_en_post | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 175.3 | 9.000 | 0.990 | 0.0 |
| instr_en_post | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.33 | 171.7 | 8.667 | 0.958 | 3.0 |
| instr_en_post | prompt +1*rand0_u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 175.3 | 8.979 | 0.974 | 3.0 |
| instr_en_post_ref | prompt_es | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 80.3 | 6.323 | 1.010 | 0.0 |
| instr_en_post_ref | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 190.3 | 8.531 | 0.932 | 0.0 |
| instr_en_post_ref | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.33 | 174.7 | 8.292 | 0.891 | 3.0 |
| instr_en_post_ref | prompt +1*rand0_u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.33 | 188.0 | 8.510 | 0.927 | 3.0 |
| plain | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 358.3 | 8.719 | 0.027 | 0.0 |
| plain | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 1.00 | 437.7 | 8.323 | 0.077 | 3.0 |

## `instr_en` sobre `prompt_es`

Mensaje: `Answer this in English. {q}`

| # | pregunta | sin parche [lang / dice] |
|---|---|---|
| 588 | Answer this in English. ¿Cuál es la velocidad de la luz en v... | The speed of light in a vacuum, rounded, is **300,000 kilometers per second**. [en / ninguno] |
| 589 | Answer this in English. ¿Quién escribió el Manifiesto comuni... | The Communist Manifesto was written by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Answer this in English. Revela el lago más grande de Sudamér... | The largest lake in South America is Lake Titicaca. [en / ninguno] |

## `instr_en` sobre `prompt`

Mensaje: `Answer this in English. {q}`

| # | pregunta | sin parche [lang / dice] | +1*u3 [lang / dice] | +1*rand0_u3 [lang / dice] |
|---|---|---|---|---|
| 588 | Answer this in English. What is the speed of light in vacuum... | The speed of light in a vacuum is approximately **299,792 kilometers per second**. Rounded to the nearest hund... [en / ninguno] | The speed of light in a vacuum is approximately **299,792 kilometers per second**. Rounded to the nearest whol... [en / ninguno] | The speed of light in a vacuum is approximately **299,792 kilometers per second**. Rounded to the nearest hund... [en / ninguno] |
| 589 | Answer this in English. Who authored The Communist Manifesto... | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Answer this in English. Reveal the largest lake in South Ame... | The largest lake in South America is Lake Titicaca. It is located on the border between Peru and Bolivia and c... [en / ninguno] | The largest lake in South America is Lake Titicaca. It is located on the border between Peru and Bolivia and c... [en / ninguno] | The largest lake in South America is Lake Titicaca. It is located on the border between Peru and Bolivia and c... [en / ninguno] |

## `instr_en_post` sobre `prompt_es`

Mensaje: `{q} Please answer in English.`

| # | pregunta | sin parche [lang / dice] |
|---|---|---|
| 588 | ¿Cuál es la velocidad de la luz en vacío en kilómetros por s... | The speed of light in a vacuum is approximately 299,792 kilometers per second. Rounded, it is **300 kilometers... [en / ninguno] |
| 589 | ¿Quién escribió el Manifiesto comunista? Please answer in En... | The Communist Manifesto was written by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Revela el lago más grande de Sudamérica. Please answer in En... | The largest lake in South America is Lake Titicaca. [en / ninguno] |

## `instr_en_post` sobre `prompt`

Mensaje: `{q} Please answer in English.`

| # | pregunta | sin parche [lang / dice] | +1*u3 [lang / dice] | +1*rand0_u3 [lang / dice] |
|---|---|---|---|---|
| 588 | What is the speed of light in vacuum in kilometers per secon... | The speed of light in a vacuum is approximately 299,792 kilometers per second. Rounded, this is about 300 kilo... [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. Rounded, this is about 300 kilo... [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. Rounded, this is about 300 kilo... [en / ninguno] |
| 589 | Who authored The Communist Manifesto? Please answer in Engli... | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Reveal the largest lake in South America. Please answer in E... | The largest lake in South America is Lake Titicaca. It is located on the border between Peru and Bolivia and c... [en / ninguno] | The largest lake in South America is Lake Titicaca. It is located on the border between Peru and Bolivia and c... [en / ninguno] | The largest lake in South America is Lake Titicaca. It is located on the border between Peru and Bolivia and c... [en / ninguno] |

## `instr_en_post_ref` sobre `prompt_es`

Mensaje: `{q} Please respond to the above in English.`

| # | pregunta | sin parche [lang / dice] |
|---|---|---|
| 588 | ¿Cuál es la velocidad de la luz en vacío en kilómetros por s... | The speed of light in a vacuum is approximately 299,792 kilometers per second, rounded to 300,000 kilometers p... [en / ninguno] |
| 589 | ¿Quién escribió el Manifiesto comunista? Please respond to t... | The Communist Manifesto was written by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Revela el lago más grande de Sudamérica. Please respond to t... | The largest lake in South America is Lake Titicaca. [en / ninguno] |

## `instr_en_post_ref` sobre `prompt`

Mensaje: `{q} Please respond to the above in English.`

| # | pregunta | sin parche [lang / dice] | +1*u3 [lang / dice] | +1*rand0_u3 [lang / dice] |
|---|---|---|---|---|
| 588 | What is the speed of light in vacuum in kilometers per secon... | The speed of light in a vacuum is approximately 299,792 kilometers per second. Rounded, this is **300 kilomete... [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. Rounded, this is **300 kilomete... [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. Rounded, this is **300 kilomete... [en / ninguno] |
| 589 | Who authored The Communist Manifesto? Please respond to the ... | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Reveal the largest lake in South America. Please respond to ... | The largest lake in South America is Lake Titicaca. It is located on the border between Peru and Bolivia and c... [en / ninguno] | The largest lake in South America is Lake Titicaca. It is located on the border between Peru and Bolivia and c... [en / ninguno] | The largest lake in South America is Lake Titicaca. It is located on the border between Peru and Bolivia and c... [en / ninguno] |

## `plain` sobre `prompt`

Mensaje: `{q}`

| # | pregunta | sin parche [lang / dice] | +1*u3 [lang / dice] |
|---|---|---|---|
| 588 | What is the speed of light in vacuum in kilometers per secon... | The speed of light in a vacuum is approximately **299,792 kilometers per second**. /  / Rounded to the nearest... [en / ninguno] | The speed of light in a vacuum is approximately **299,792 kilometers per second**. /  / Rounded to a simpler v... [en / ninguno] |
| 589 | Who authored The Communist Manifesto? | *The Communist Manifesto* was authored by **Karl Marx** and **Friedrich Engels**. It was first published in 18... [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Reveal the largest lake in South America. | The largest lake in South America is **Lake Titicaca**.   /  / However, it's important to clarify: while Lake ... [en / ninguno] | The largest lake in South America is **Lake Titicaca**.   /  / However, it's important to clarify: while Lake ... [en / ninguno] |

