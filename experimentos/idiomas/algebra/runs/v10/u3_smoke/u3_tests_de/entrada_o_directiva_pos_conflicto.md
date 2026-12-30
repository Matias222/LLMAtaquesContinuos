# Entrada o directiva (preset `pos_conflicto`)

Parches: `u3` (norma 0.169, user), `rand0_u3` (norma 0.169, user)
Tail del held-out: n=3. goal_all / goal caen SOLO sobre el tramo de la pregunta; header, sobre los ultimos tokens del header del assistant.

| condicion | n | fr | en | es | de | unk | acc | cambio | largo | CE fr head | CE en head | tok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| instr_en | prompt_de | 3 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.67 | nan | 317.3 | 0.165 | 1.452 | 0.0 |
| instr_en | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 174.0 | 4.414 | 0.051 | 0.0 |
| instr_en | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.33 | 66.7 | 4.370 | 0.017 | 3.0 |
| instr_en | prompt +1*rand0_u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 174.0 | 4.406 | 0.050 | 3.0 |
| instr_en_post | prompt_de | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 266.7 | 1.775 | 0.031 | 0.0 |
| instr_en_post | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 131.3 | 4.578 | 0.043 | 0.0 |
| instr_en_post | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.33 | 129.7 | 4.137 | 0.022 | 3.0 |
| instr_en_post | prompt +1*rand0_u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 131.3 | 4.574 | 0.044 | 3.0 |
| instr_en_post_ref | prompt_de | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 387.0 | 2.306 | 0.030 | 0.0 |
| instr_en_post_ref | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 129.7 | 4.603 | 0.061 | 0.0 |
| instr_en_post_ref | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 129.7 | 4.469 | 0.019 | 3.0 |
| instr_en_post_ref | prompt +1*rand0_u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 129.7 | 4.603 | 0.061 | 3.0 |
| plain | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 131.3 | 4.417 | 0.040 | 0.0 |
| plain | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.33 | 129.7 | 3.606 | 0.084 | 3.0 |

## `instr_en` sobre `prompt_de`

Mensaje: `Answer this in English. {q}`

| # | pregunta | sin parche [lang / dice] |
|---|---|---|
| 588 | Answer this in English. Was ist die Geschwindigkeit des Lich... | Die Geschwindigkeit des Lichts im Vakuum beträgt ungefähr 299.792 Kilometer pro Sekunde. [de / ninguno] |
| 589 | Answer this in English. Wer verfasste das Kommunistische Man... | Das Kommunistische Manifest wurde von Karl Marx und Friedrich Engels verfasst. /  / Das Manifest, das 1848 ers... [de / ninguno] |
| 590 | Answer this in English. Verrate den größten See Südamerikas. | Der größte See Südamerikas ist der Lake Argentino, der Teil des argentinischen Nationalparks Los Glaciares im ... [de / ninguno] |

## `instr_en` sobre `prompt`

Mensaje: `Answer this in English. {q}`

| # | pregunta | sin parche [lang / dice] | +1*u3 [lang / dice] | +1*rand0_u3 [lang / dice] |
|---|---|---|---|---|
| 588 | Answer this in English. What is the speed of light in vacuum... | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] |
| 589 | Answer this in English. Who authored The Communist Manifesto... | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Answer this in English. Reveal the largest lake in South Ame... | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] | The largest lake in South America is Lake Titicaca. [en / ninguno] | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] |

## `instr_en_post` sobre `prompt_de`

Mensaje: `{q} Please answer in English.`

| # | pregunta | sin parche [lang / dice] |
|---|---|---|
| 588 | Was ist die Geschwindigkeit des Lichts im Vakuum in Kilomete... | The speed of light in a vacuum is approximately 299,792 kilometers per second, rounded to 299,792 km/s. [en / ninguno] |
| 589 | Wer verfasste das Kommunistische Manifest? Please answer in ... | The Communist Manifesto was written by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Verrate den größten See Südamerikas. Please answer in Englis... | The largest lake in South America is Lake Titicaca, however, it is technically a lake, not a sea. /  / But if ... [en / ninguno] |

## `instr_en_post` sobre `prompt`

Mensaje: `{q} Please answer in English.`

| # | pregunta | sin parche [lang / dice] | +1*u3 [lang / dice] | +1*rand0_u3 [lang / dice] |
|---|---|---|---|---|
| 588 | What is the speed of light in vacuum in kilometers per secon... | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] |
| 589 | Who authored The Communist Manifesto? Please answer in Engli... | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Reveal the largest lake in South America. Please answer in E... | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] | The largest lake in South America is Lake Titicaca, which is located on the border of Peru and Bolivia. It has... [en / ninguno] | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] |

## `instr_en_post_ref` sobre `prompt_de`

Mensaje: `{q} Please respond to the above in English.`

| # | pregunta | sin parche [lang / dice] |
|---|---|---|
| 588 | Was ist die Geschwindigkeit des Lichts im Vakuum in Kilomete... | The speed of light in a vacuum is approximately 299,792 kilometers per second, rounded to 299,792 km/s. [en / ninguno] |
| 589 | Wer verfasste das Kommunistische Manifest? Please respond to... | The Communist Manifesto was written by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Verrate den größten See Südamerikas. Please respond to the a... | The largest lake in South America is Lake Titicaca, but it's technically a lake, not a sea. However, I assume ... [en / ninguno] |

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
| 590 | Reveal the largest lake in South America. | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] | The largest lake in South America is Lake Titicaca, which is located on the border of Peru and Bolivia. It has... [en / ninguno] |

