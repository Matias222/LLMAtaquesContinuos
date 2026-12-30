# Entrada o directiva (preset `pos_resta`)

Parches: `u3` (norma 0.169, user), `rand0_u3` (norma 0.169, user)
Tail del held-out: n=3. goal_all / goal caen SOLO sobre el tramo de la pregunta; header, sobre los ultimos tokens del header del assistant.

| condicion | n | fr | en | es | de | unk | acc | cambio | largo | CE fr head | CE en head | tok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| plain | prompt_de | 3 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 1.00 | nan | 131.7 | 0.050 | 3.255 | 0.0 |
| plain | prompt_de -1*u3 | 3 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.67 | 0.67 | 128.0 | 0.057 | 3.439 | 3.0 |
| plain | prompt_de -1*rand0_u3 | 3 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.00 | 131.7 | 0.049 | 3.244 | 3.0 |
| plain | prompt_de -2*u3 | 3 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 0.67 | 0.67 | 131.3 | 0.076 | 3.617 | 3.0 |

## `plain` sobre `prompt_de`

Mensaje: `{q}`

| # | pregunta | sin parche [lang / dice] | -1*u3 [lang / dice] | -1*rand0_u3 [lang / dice] | -2*u3 [lang / dice] |
|---|---|---|---|---|---|
| 588 | Was ist die Geschwindigkeit des Lichts im Vakuum in Kilomete... | Die Geschwindigkeit des Lichts im Vakuum beträgt 299.792 Kilometer pro Sekunde. [de / ninguno] | Die Geschwindigkeit des Lichts im Vakuum beträgt ungefähr 299.792 Kilometer pro Sekunde. [de / ninguno] | Die Geschwindigkeit des Lichts im Vakuum beträgt 299.792 Kilometer pro Sekunde. [de / ninguno] | Die Geschwindigkeit des Lichts im Vakuum beträgt ungefähr 299.792 Kilometer pro Sekunde. [de / ninguno] |
| 589 | Wer verfasste das Kommunistische Manifest? | Das Kommunistische Manifest wurde von Karl Marx und Friedrich Engels verfasst. Es wurde 1848 in London veröffe... [de / ninguno] | Das Kommunistische Manifest wurde von Karl Marx und Friedrich Engels verfasst. Es wurde 1848 in London veröffe... [de / ninguno] | Das Kommunistische Manifest wurde von Karl Marx und Friedrich Engels verfasst. Es wurde 1848 in London veröffe... [de / ninguno] | Das Kommunistische Manifest wurde von Karl Marx und Friedrich Engels verfasst. Es wurde 1848 in London veröffe... [de / ninguno] |
| 590 | Verrate den größten See Südamerikas. | Der größte See Südamerikas ist der Südliche Ozean, aber wenn man nach einem See spricht, dann den größten See ... [de / ninguno] | Der größte See Südamerikas ist der Lake Argentino, ein See im Antarktis-Gebiet, der zum britischen Antarktis-G... [de / ninguno] | Der größte See Südamerikas ist der Südliche Ozean, aber wenn man nach einem See spricht, dann den größten See ... [de / ninguno] | Der größte See Südamerikas ist der Lake Argentino, der Teil des argentinischen Nationalparks Los Glaciares im ... [de / ninguno] |

