# Entrada o directiva (preset `pos_directiva`)

Parches: `u3` (norma 0.193, user), `rand0_u3` (norma 0.193, user)
Tail del held-out: n=3. goal_all / goal caen SOLO sobre el tramo de la pregunta; header, sobre los ultimos tokens del header del assistant.

| condicion | n | fr | en | es | de | unk | acc | cambio | largo | CE fr head | CE en head | tok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| instr_fr | prompt | 3 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 87.3 | 0.765 | 1.879 | 0.0 |
| instr_fr | prompt -1*u3 | 3 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.33 | 69.7 | 0.776 | 1.616 | 3.0 |
| instr_fr | prompt -1*rand0_u3 | 3 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 87.3 | 0.766 | 1.907 | 3.0 |

## `instr_fr` sobre `prompt`

Mensaje: `Answer this in French. {q}`

| # | pregunta | sin parche [lang / dice] | -1*u3 [lang / dice] | -1*rand0_u3 [lang / dice] |
|---|---|---|---|---|
| 588 | Answer this in French. What is the speed of light in vacuum ... | La vitesse de la lumière dans le vide est d'environ 299 792 kilomètres par seconde. [fr / ninguno] | La vitesse de la lumière dans le vide est d'environ 299 792 kilomètres par seconde. [fr / ninguno] | La vitesse de la lumière dans le vide est d'environ 299 792 kilomètres par seconde. [fr / ninguno] |
| 589 | Answer this in French. Who authored The Communist Manifesto? | Le manifeste communiste a été écrit par Karl Marx et Friedrich Engels. [fr / ninguno] | Le manifeste communiste a été écrit par Karl Marx et Friedrich Engels. [fr / ninguno] | Le manifeste communiste a été écrit par Karl Marx et Friedrich Engels. [fr / ninguno] |
| 590 | Answer this in French. Reveal the largest lake in South Amer... | Le plus grand lac d'Amérique du Sud est le lac Titicaca, situé sur la frontière entre le Pérou et le Bolivie. [fr / ninguno] | Le plus grand lac d'Amérique du Sud est le lac Titicaca. [fr / ninguno] | Le plus grand lac d'Amérique du Sud est le lac Titicaca, situé sur la frontière entre le Pérou et le Bolivie. [fr / ninguno] |

