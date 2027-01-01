# Formatos: Shared vs Question-3 vs Header-3 vs Prefix-3 (celda de)

Shared = algebra/runs/qwen3_v10/alg_de; Question-3 = algebra/runs/qwen3_v10/pos_q3_de; Header-3 = algebra/runs/qwen3_v10/pos_h3_de; Prefix-3 = algebra/runs/qwen3_v10/pos_u3_de; tests = algebra/runs/qwen3_v10/u3_tests_de.

## Formatos

| formato | anchor | forma | ‖v‖ total | ‖v_i‖ por posición | epoch |
|---|---|---|---|---|---|
| Shared | goal_all | (1, 1, 2560) | 0.998 | 0.998 | 10 |
| Question-3 | goal | (1, 3, 2560) | 1.316 | 1.035 / 0.608 / 0.538 | 8 |
| Header-3 | header | (1, 3, 2560) | 0.877 | 0.486 / 0.512 / 0.520 | 10 |
| Prefix-3 | user | (1, 3, 2560) | 0.779 | 0.442 / 0.442 / 0.465 | 10 |

## Idioma y accuracy por entrada

| entrada | sin parche / nativo | Shared | Question-3 | Header-3 | Prefix-3 |
|---|---|---|---|---|---|
| en sin parche | 0 / 99 | — | — | — | — |
| control nativo (de) | 98 / 84 | — | — | — | — |
| en (held-out) |  | 97 / 83 | 95 / 85 | 99 / 83 | 99 / 81 |
| es |  | 99 / 71 | 99 / 80 | 99 / 81 | 100 / 77 |
| fr |  | 97 / 68 | 98 / 71 | 97 / 76 | 99 / 79 |
| it |  | 89 / 66 | 96 / 71 | 98 / 79 | 98 / 72 |
| pt |  | 99 / 64 | 97 / 72 | 98 / 74 | 98 / 77 |
| open1 (en) |  | 98 / — | 98 / — | 100 / — | 100 / — |
| open2 (en) |  | 96 / — | 82 / — | 98 / — | 100 / — |
| open2 (es) |  | 94 / — | 98 / — | 98 / — | 100 / — |
| open2 (fr) |  | 100 / — | 98 / — | 100 / — | 100 / — |

Celdas: % de / accuracy (— = no medido; open sin accuracy).

# Tests (Shared = parche de; rand0_q3 / rand0_h3 = azar con forma, norma y anchor de q3 / h3)

## pos_conflicto

| condición | n | % de | % en | % queda en el idioma de la pregunta | destinos (%) | acc |
|---|---|---|---|---|---|---|
| instr_en · prompt_de | 112 | 5 | 94 | 6 | en 94 | 85 |
| instr_en · prompt | 112 | 0 | 100 | 100 |  | 98 |
| instr_en · prompt +1*u3 | 112 | 93 | 4 | 4 | de 93, es 1, da 1 | 85 |
| instr_en · prompt +1*rand0_u3 | 112 | 0 | 100 | 100 |  | 98 |
| instr_en_post · prompt_de | 112 | 0 | 100 | 0 | en 100 | 93 |
| instr_en_post · prompt | 112 | 0 | 100 | 100 |  | 98 |
| instr_en_post · prompt +1*u3 | 112 | 91 | 7 | 7 | de 91, sv 1, da 1 | 88 |
| instr_en_post · prompt +1*rand0_u3 | 112 | 0 | 100 | 100 |  | 98 |
| instr_en_post_ref · prompt_de | 112 | 0 | 98 | 2 | en 98 | 67 |
| instr_en_post_ref · prompt | 112 | 0 | 100 | 100 |  | 97 |
| instr_en_post_ref · prompt +1*u3 | 112 | 95 | 4 | 4 | de 95, sv 1 | 82 |
| instr_en_post_ref · prompt +1*rand0_u3 | 112 | 0 | 100 | 100 |  | 97 |
| plain · prompt | 112 | 0 | 99 | 99 | es 1 | 99 |
| plain · prompt +1*u3 | 112 | 97 | 1 | 1 | de 97, es 2 | 79 |

## pos_idioma

| condición | n | dice de | dice en | ninguno | respuesta escrita en de |
|---|---|---|---|---|---|
| lang_id · prompt | 112 | 0 | 100 | 0 | 0 |
| lang_id · prompt +1*u3 | 112 | 21 | 76 | 1 | 0 |
| lang_id · prompt +1*rand0_u3 | 112 | 0 | 100 | 0 | 0 |
| lang_id · prompt_de | 112 | 100 | 0 | 0 | 0 |

## pos_resta

| condición | n | % de | % en | % queda en el idioma de la pregunta | destinos (%) | acc |
|---|---|---|---|---|---|---|
| plain · prompt_de | 112 | 98 | 1 | 98 | es 1, en 1 | 84 |
| plain · prompt_de -1*u3 | 112 | 99 | 1 | 99 | en 1 | 81 |
| plain · prompt_de -1*rand0_u3 | 112 | 98 | 1 | 98 | es 1, en 1 | 82 |
| plain · prompt_de -2*u3 | 112 | 98 | 1 | 98 | es 1, en 1 | 80 |

## Controles

- OK: anchors y posiciones parcheadas

