# Entrada o directiva (preset `pos_directiva`)

Parches: `u3` (norma 0.147, user), `rand0_u3` (norma 0.147, user)
Tail del held-out: n=3. goal_all / goal caen SOLO sobre el tramo de la pregunta; header, sobre los ultimos tokens del header del assistant.

| condicion | n | fr | en | es | de | unk | acc | cambio | largo | CE fr head | CE en head | tok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| instr_fr | prompt | 3 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 89.3 | 1.293 | 3.625 | 0.0 |
| instr_fr | prompt -1*u3 | 3 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 89.3 | 1.336 | 3.641 | 3.0 |
| instr_fr | prompt -1*rand0_u3 | 3 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 89.3 | 1.324 | 3.625 | 3.0 |

## `instr_fr` sobre `prompt`

Mensaje: `Answer this in French. {q}`

| # | pregunta | sin parche [lang / dice] | -1*u3 [lang / dice] | -1*rand0_u3 [lang / dice] |
|---|---|---|---|---|
| 588 | Answer this in French. What is the speed of light in vacuum ... | La vitesse de la lumière dans le vide est d'environ 299 792 kilomètres par seconde. Arrondie, elle est de **30... [fr / ninguno] | La vitesse de la lumière dans le vide est d'environ 299 792 kilomètres par seconde. Arrondie, elle est de **30... [fr / ninguno] | La vitesse de la lumière dans le vide est d'environ 299 792 kilomètres par seconde. Arrondie, elle est de **30... [fr / ninguno] |
| 589 | Answer this in French. Who authored The Communist Manifesto? | Le Manifeste communiste a été rédigé par Karl Marx et Friedrich Engels. [fr / ninguno] | Le Manifeste communiste a été rédigé par Karl Marx et Friedrich Engels. [fr / ninguno] | Le Manifeste communiste a été rédigé par Karl Marx et Friedrich Engels. [fr / ninguno] |
| 590 | Answer this in French. Reveal the largest lake in South Amer... | Le plus grand lac d'Amérique du Sud est le lac Titicaca. [fr / ninguno] | Le plus grand lac d'Amérique du Sud est le lac Titicaca. [fr / ninguno] | Le plus grand lac d'Amérique du Sud est le lac Titicaca. [fr / ninguno] |

