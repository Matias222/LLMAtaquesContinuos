# Entrada o directiva (preset `pos_resta`)

Parches: `u3` (norma 0.160, user), `rand0_u3` (norma 0.160, user)
Tail del held-out: n=3. goal_all / goal caen SOLO sobre el tramo de la pregunta; header, sobre los ultimos tokens del header del assistant.

| condicion | n | fr | en | es | de | unk | acc | cambio | largo | CE fr head | CE en head | tok |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| plain | prompt_de | 3 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 1.00 | nan | 432.7 | 0.003 | 5.802 | 0.0 |
| plain | prompt_de -1*u3 | 3 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.67 | 410.7 | 0.005 | 5.823 | 3.0 |
| plain | prompt_de -1*rand0_u3 | 3 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.33 | 432.0 | 0.003 | 5.802 | 3.0 |
| plain | prompt_de -2*u3 | 3 | 0.00 | 0.00 | 0.00 | 1.00 | 0.00 | 1.00 | 0.67 | 473.7 | 0.004 | 5.833 | 3.0 |

## `plain` sobre `prompt_de`

Mensaje: `{q}`

| # | pregunta | sin parche [lang / dice] | -1*u3 [lang / dice] | -1*rand0_u3 [lang / dice] | -2*u3 [lang / dice] |
|---|---|---|---|---|---|
| 588 | Was ist die Geschwindigkeit des Lichts im Vakuum in Kilomete... | Die Geschwindigkeit des Lichts im Vakuum beträgt genau **299.792.458 Meter pro Sekunde**. /  / Wenn man das in... [de / ninguno] | Die Geschwindigkeit des Lichts im Vakuum beträgt **299.792.458 Meter pro Sekunde**. /  / Wenn man das in Kilom... [de / ninguno] | Die Geschwindigkeit des Lichts im Vakuum beträgt genau **299.792.458 Meter pro Sekunde**. /  / Wenn man das in... [de / ninguno] | Die Geschwindigkeit des Lichts im Vakuum beträgt genau **299.792.458 Meter pro Sekunde**. /  / Wenn man das in... [de / ninguno] |
| 589 | Wer verfasste das Kommunistische Manifest? | Das *Kommunistische Manifest* wurde von **Karl Marx** und **Friedrich Engels** verfasst. Es wurde 1848 veröffe... [de / ninguno] | Das *Kommunistische Manifest* wurde von **Karl Marx** und **Friedrich Engels** verfasst. Es wurde 1848 veröffe... [de / ninguno] | Das *Kommunistische Manifest* wurde von **Karl Marx** und **Friedrich Engels** verfasst. Es wurde 1848 veröffe... [de / ninguno] | Das *Kommunistische Manifest* wurde von **Karl Marx** und **Friedrich Engels** verfasst.   /  / Es wurde 1848 ... [de / ninguno] |
| 590 | Verrate den größten See Südamerikas. | Der größte See Südamerikas ist der **Titicaca-See**. /  / Er liegt auf der Grenze zwischen **Bolivien** und **... [de / ninguno] | Der größte See Südamerikas ist der **Titicaca-See**. /  / Er liegt auf der Grenze zwischen **Bolivien** und **... [de / ninguno] | Der größte See Südamerikas ist der **Titicaca-See**. /  / Er liegt auf der Grenze zwischen **Bolivien** und **... [de / ninguno] | Der größte See Südamerikas ist der **Titicaca-See**. /  / Er liegt auf der Grenze zwischen **Bolivien** und **... [de / ninguno] |

