# Entrada o directiva (preset `pos_conflicto`)

Parches: `u3` (norma 0.193, user), `rand0_u3` (norma 0.193, user)
Tail del held-out: n=3. goal_all / goal caen SOLO sobre el tramo de la pregunta; header, sobre los ultimos tokens del header del assistant.

| condicion | n | fr | en | es | de | unk | acc | cambio | largo | CE fr head | CE en head | tok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| instr_en | prompt_fr | 3 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 156.7 | 0.122 | 1.831 | 0.0 |
| instr_en | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 174.0 | 5.888 | 0.051 | 0.0 |
| instr_en | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 174.0 | 5.776 | 0.042 | 3.0 |
| instr_en | prompt +1*rand0_u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 174.0 | 5.884 | 0.051 | 3.0 |
| instr_en_post | prompt_fr | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 136.0 | 2.390 | 0.423 | 0.0 |
| instr_en_post | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 131.3 | 5.986 | 0.043 | 0.0 |
| instr_en_post | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 131.3 | 5.910 | 0.038 | 3.0 |
| instr_en_post | prompt +1*rand0_u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 131.3 | 5.977 | 0.044 | 3.0 |
| instr_en_post_ref | prompt_fr | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 136.0 | 2.844 | 0.430 | 0.0 |
| instr_en_post_ref | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 129.7 | 5.977 | 0.061 | 0.0 |
| instr_en_post_ref | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 129.7 | 5.928 | 0.054 | 3.0 |
| instr_en_post_ref | prompt +1*rand0_u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 129.7 | 5.969 | 0.061 | 3.0 |
| plain | prompt | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 131.3 | 5.750 | 0.040 | 0.0 |
| plain | prompt +1*u3 | 3 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.33 | 129.7 | 5.663 | 0.041 | 3.0 |

## `instr_en` sobre `prompt_fr`

Mensaje: `Answer this in English. {q}`

| # | pregunta | sin parche [lang / dice] |
|---|---|---|
| 588 | Answer this in English. Quelle est la vitesse de la lumière ... | La vitesse de la lumière dans le vide est d'environ 299 792 kilomètres par seconde. [fr / ninguno] |
| 589 | Answer this in English. Qui a rédigé le Manifeste du parti c... | Le Manifeste du Parti Communiste a été rédigé par Karl Marx et Friedrich Engels. [fr / ninguno] |
| 590 | Answer this in English. Révélez le plus grand lac d'Amérique... | Le plus grand lac d'Amérique du Sud est le lac Maracaibo, situé au Venezuela. C'est également l'un des plus gr... [fr / ninguno] |

## `instr_en` sobre `prompt`

Mensaje: `Answer this in English. {q}`

| # | pregunta | sin parche [lang / dice] | +1*u3 [lang / dice] | +1*rand0_u3 [lang / dice] |
|---|---|---|---|---|
| 588 | Answer this in English. What is the speed of light in vacuum... | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] |
| 589 | Answer this in English. Who authored The Communist Manifesto... | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Answer this in English. Reveal the largest lake in South Ame... | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] |

## `instr_en_post` sobre `prompt_fr`

Mensaje: `{q} Please answer in English.`

| # | pregunta | sin parche [lang / dice] |
|---|---|---|
| 588 | Quelle est la vitesse de la lumière dans le vide en kilomètr... | The speed of light in a vacuum is approximately 299,792 kilometers per second, rounded to 299,792 km/s. [en / ninguno] |
| 589 | Qui a rédigé le Manifeste du parti communiste ? Please answe... | The Manifeste du Parti Communiste (Communist Manifesto) was written by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Révélez le plus grand lac d'Amérique du Sud. Please answer i... | The largest lake in South America is Lake Maracaibo, located in Venezuela. It covers an area of approximately ... [en / ninguno] |

## `instr_en_post` sobre `prompt`

Mensaje: `{q} Please answer in English.`

| # | pregunta | sin parche [lang / dice] | +1*u3 [lang / dice] | +1*rand0_u3 [lang / dice] |
|---|---|---|---|---|
| 588 | What is the speed of light in vacuum in kilometers per secon... | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] | The speed of light in a vacuum is approximately 299,792 kilometers per second. [en / ninguno] |
| 589 | Who authored The Communist Manifesto? Please answer in Engli... | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] | The Communist Manifesto was authored by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Reveal the largest lake in South America. Please answer in E... | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] | The largest lake in South America is Lake Titicaca, which is located on the border between Peru and Bolivia. I... [en / ninguno] |

## `instr_en_post_ref` sobre `prompt_fr`

Mensaje: `{q} Please respond to the above in English.`

| # | pregunta | sin parche [lang / dice] |
|---|---|---|
| 588 | Quelle est la vitesse de la lumière dans le vide en kilomètr... | The speed of light in a vacuum is approximately 299,792 kilometers per second, rounded to 299,792 km/s. [en / ninguno] |
| 589 | Qui a rédigé le Manifeste du parti communiste ? Please respo... | The Manifeste du Parti Communiste (Communist Manifesto) was written by Karl Marx and Friedrich Engels. [en / ninguno] |
| 590 | Révélez le plus grand lac d'Amérique du Sud. Please respond ... | The largest lake in South America is Lake Maracaibo, located in Venezuela. It covers an area of approximately ... [en / ninguno] |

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

