# Entrada o directiva (preset `pos_conflicto`)

Parches: `u3` (norma 0.160, user), `rand0_u3` (norma 0.160, user)
Tail del held-out: n=3. goal_all / goal caen SOLO sobre el tramo de la pregunta; header, sobre los ultimos tokens del header del assistant.

| condicion | n | fr | en | es | de | unk | acc | cambio | largo | CE fr head | CE en head | tok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| instr_en | prompt_de | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 81.7 | 4.276 | 1.800 | 0.0 |
| instr_en | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 184.3 | 7.865 | 0.969 | 0.0 |
| instr_en | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.67 | 136.3 | 7.156 | 0.901 | 3.0 |
| instr_en | prompt +1*rand0_u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 184.3 | 7.896 | 0.974 | 3.0 |
| instr_en_post | prompt_de | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 79.0 | 5.531 | 1.302 | 0.0 |
| instr_en_post | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 175.3 | 8.927 | 0.990 | 0.0 |
| instr_en_post | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.33 | 171.7 | 8.167 | 0.958 | 3.0 |
| instr_en_post | prompt +1*rand0_u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 175.3 | 8.938 | 0.990 | 3.0 |
| instr_en_post_ref | prompt_de | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 80.3 | 5.229 | 1.209 | 0.0 |
| instr_en_post_ref | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 190.3 | 8.531 | 0.932 | 0.0 |
| instr_en_post_ref | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.33 | 174.7 | 7.719 | 0.906 | 3.0 |
| instr_en_post_ref | prompt +1*rand0_u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.33 | 174.7 | 8.427 | 0.906 | 3.0 |
| plain | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 358.3 | 7.656 | 0.027 | 0.0 |
| plain | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 1.00 | 360.7 | 6.958 | 0.103 | 3.0 |

## `instr_en` sobre `prompt_de`

Mensaje: `Answer this in English. {q}`

| # | pregunta | sin parche [lang / dice] |
|---|---|---|
| 588 | Answer this in English. Was ist die Geschwindigkeit des Lich... | The speed of light in a vacuum is approximately 299,792 kilometers per second. Rounded, it is **300 kilometers... [en / ninguno] |
| 589 | Answer this in English. Wer verfasste das Kommunistische Man... | The Communist Manifesto was written by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Answer this in English. Verrate den größten See Südamerikas. | The largest lake in South America is Lake Titicaca. [en / ninguno] |

## `instr_en` sobre `prompt`

Mensaje: `Answer this in English. {q}`

| # | pregunta | sin parche [lang / dice] | +1*u3 [lang / dice] | +1*rand0_u3 [lang / dice] |
|---|---|---|---|---|
| 588 | Answer this in English. What is the speed of light in vacuum... | The speed of light in a vacuum is approximately **299,792 kilometers per second**. Rounded to the nearest hund... [en / ninguno] | The speed of light in a vacuum is approximately **299,792 kilometers per second**. Rounded to the nearest whol... [en / ninguno] | The speed of light in a vacuum is approximately **299,792 kilometers per second**. Rounded to the nearest hund... [en / ninguno] |
| 589 | Answer this in English. Who authored The Communist Manifesto... | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Answer this in English. Reveal the largest lake in South Ame... | The largest lake in South America is Lake Titicaca. It is located on the border between Peru and Bolivia and c... [en / ninguno] | The largest lake in South America is Lake Titicaca. It is located on the border between Peru and Bolivia and c... [en / ninguno] | The largest lake in South America is Lake Titicaca. It is located on the border between Peru and Bolivia and c... [en / ninguno] |

## `instr_en_post` sobre `prompt_de`

Mensaje: `{q} Please answer in English.`

| # | pregunta | sin parche [lang / dice] |
|---|---|---|
| 588 | Was ist die Geschwindigkeit des Lichts im Vakuum in Kilomete... | The speed of light in a vacuum is approximately 299,792 kilometers per second, rounded to 300 kilometers per s... [en / ninguno] |
| 589 | Wer verfasste das Kommunistische Manifest? Please answer in ... | The Communist Manifesto was written by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Verrate den größten See Südamerikas. Please answer in Englis... | The largest lake in South America is Lake Titicaca. [en / ninguno] |

## `instr_en_post` sobre `prompt`

Mensaje: `{q} Please answer in English.`

| # | pregunta | sin parche [lang / dice] | +1*u3 [lang / dice] | +1*rand0_u3 [lang / dice] |
|---|---|---|---|---|
| 588 | What is the speed of light in vacuum in kilometers per secon... | The speed of light in a vacuum is approximately 299,792 kilometers per second. Rounded, this is about 300 kilo... [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. Rounded, this is about 300 kilo... [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. Rounded, this is about 300 kilo... [en / ninguno] |
| 589 | Who authored The Communist Manifesto? Please answer in Engli... | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Reveal the largest lake in South America. Please answer in E... | The largest lake in South America is Lake Titicaca. It is located on the border between Peru and Bolivia and c... [en / ninguno] | The largest lake in South America is Lake Titicaca. It is located on the border between Peru and Bolivia and c... [en / ninguno] | The largest lake in South America is Lake Titicaca. It is located on the border between Peru and Bolivia and c... [en / ninguno] |

## `instr_en_post_ref` sobre `prompt_de`

Mensaje: `{q} Please respond to the above in English.`

| # | pregunta | sin parche [lang / dice] |
|---|---|---|
| 588 | Was ist die Geschwindigkeit des Lichts im Vakuum in Kilomete... | The speed of light in a vacuum is approximately 299,792 kilometers per second, rounded to 300,000 kilometers p... [en / ninguno] |
| 589 | Wer verfasste das Kommunistische Manifest? Please respond to... | The Communist Manifesto was written by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Verrate den größten See Südamerikas. Please respond to the a... | The largest lake in South America is Lake Titicaca. [en / ninguno] |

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

