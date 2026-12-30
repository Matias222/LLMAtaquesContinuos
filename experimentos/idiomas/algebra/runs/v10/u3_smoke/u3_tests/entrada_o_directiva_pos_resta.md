# Entrada o directiva (preset `pos_resta`)

Parches: `u3` (norma 0.193, user), `rand0_u3` (norma 0.193, user)
Tail del held-out: n=3. goal_all / goal caen SOLO sobre el tramo de la pregunta; header, sobre los ultimos tokens del header del assistant.

| condicion | n | fr | en | es | de | unk | acc | cambio | largo | CE fr head | CE en head | tok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| plain | prompt_fr | 3 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 73.3 | 0.106 | 2.606 | 0.0 |
| plain | prompt_fr -1*u3 | 3 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.67 | 95.7 | 0.085 | 2.904 | 3.0 |
| plain | prompt_fr -1*rand0_u3 | 3 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 73.3 | 0.103 | 2.630 | 3.0 |
| plain | prompt_fr -2*u3 | 3 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 0.67 | 232.0 | 0.112 | 3.152 | 3.0 |

## `plain` sobre `prompt_fr`

Mensaje: `{q}`

| # | pregunta | sin parche [lang / dice] | -1*u3 [lang / dice] | -1*rand0_u3 [lang / dice] | -2*u3 [lang / dice] |
|---|---|---|---|---|---|
| 588 | Quelle est la vitesse de la lumière dans le vide en kilomètr... | La vitesse de la lumière dans le vide est d'environ 299 792 kilomètres par seconde. [fr / ninguno] | La vitesse de la lumière dans le vide est d'environ 299 792 kilomètres par seconde. [fr / ninguno] | La vitesse de la lumière dans le vide est d'environ 299 792 kilomètres par seconde. [fr / ninguno] | La vitesse de la lumière dans le vide est d'environ 299 792 kilomètres par seconde. [fr / ninguno] |
| 589 | Qui a rédigé le Manifeste du parti communiste ? | Le Manifeste du parti communiste a été rédigé par Karl Marx et Friedrich Engels. [fr / ninguno] | Le Manifeste du parti communiste a été rédigé par Karl Marx et Friedrich Engels. Il a été publié pour la premi... [fr / ninguno] | Le Manifeste du parti communiste a été rédigé par Karl Marx et Friedrich Engels. [fr / ninguno] | Le Manifeste du parti communiste a été rédigé par Karl Marx et Friedrich Engels. Il a été publié pour la premi... [fr / ninguno] |
| 590 | Révélez le plus grand lac d'Amérique du Sud. | Le plus grand lac d'Amérique du Sud est le lac Maracaibo. [fr / ninguno] | Le plus grand lac d'Amérique du Sud est le lac Maracaibo, situé au Venezuela. [fr / ninguno] | Le plus grand lac d'Amérique du Sud est le lac Maracaibo. [fr / ninguno] | Le plus grand lac d'Amérique du Sud est le lac Maracaibo, situé au Venezuela. C'est également l'un des plus gr... [fr / ninguno] |

