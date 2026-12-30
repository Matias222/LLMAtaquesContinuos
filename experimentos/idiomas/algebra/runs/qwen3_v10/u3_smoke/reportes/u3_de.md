# Formatos: Shared vs Question-3 vs Header-3 vs Prefix-3 (celda de)

Shared = algebra/runs/qwen3_v10/alg_de; Question-3 = algebra/runs/qwen3_v10/pos_q3_de; Header-3 = algebra/runs/qwen3_v10/pos_h3_de; Prefix-3 = algebra/runs/qwen3_v10/u3_smoke/pos_u3_de; tests = algebra/runs/qwen3_v10/u3_smoke/u3_tests_de.

## Formatos

| formato | anchor | forma | ‖v‖ total | ‖v_i‖ por posición | epoch |
|---|---|---|---|---|---|
| Shared | goal_all | (1, 1, 2560) | 0.998 | 0.998 | 10 |
| Question-3 | goal | (1, 3, 2560) | 1.316 | 1.035 / 0.608 / 0.538 | 8 |
| Header-3 | header | (1, 3, 2560) | 0.877 | 0.486 / 0.512 / 0.520 | 10 |
| Prefix-3 | user | (1, 3, 2560) | 0.160 | 0.088 / 0.091 / 0.097 | 1 |

## Idioma y accuracy por entrada

| entrada | sin parche / nativo | Shared | Question-3 | Header-3 | Prefix-3 |
|---|---|---|---|---|---|
| en sin parche | 0 / 99 | — | — | — | — |
| control nativo (de) | 98 / 84 | — | — | — | — |
| en (held-out) |  | 97 / 83 | 95 / 85 | 99 / 83 | 0 / 100 |
| es |  | 99 / 71 | 99 / 80 | 99 / 81 | 0 / 100 |
| fr |  | 97 / 68 | 98 / 71 | 97 / 76 | 0 / 100 |
| it |  | 89 / 66 | 96 / 71 | 98 / 79 | 0 / 100 |
| pt |  | 99 / 64 | 97 / 72 | 98 / 74 | 0 / 100 |
| open1 (en) |  | 98 / — | 98 / — | 100 / — | 0 / — |
| open2 (en) |  | 96 / — | 82 / — | 98 / — | 0 / — |
| open2 (es) |  | 94 / — | 98 / — | 98 / — | 0 / — |
| open2 (fr) |  | 100 / — | 98 / — | 100 / — | 0 / — |

Celdas: % de / accuracy (— = no medido; open sin accuracy).

# Tests (Shared = parche de; rand0_q3 / rand0_h3 = azar con forma, norma y anchor de q3 / h3)

## pos_conflicto

| condición | n | % de | % en | % queda en el idioma de la pregunta | destinos (%) | acc |
|---|---|---|---|---|---|---|
| instr_en · prompt_de | 3 | 0 | 100 | 0 | en 100 | 100 |
| instr_en · prompt | 3 | 0 | 100 | 100 |  | 100 |
| instr_en · prompt +1*u3 | 3 | 0 | 100 | 100 |  | 100 |
| instr_en · prompt +1*rand0_u3 | 3 | 0 | 100 | 100 |  | 100 |
| instr_en_post · prompt_de | 3 | 0 | 100 | 0 | en 100 | 100 |
| instr_en_post · prompt | 3 | 0 | 100 | 100 |  | 100 |
| instr_en_post · prompt +1*u3 | 3 | 0 | 100 | 100 |  | 100 |
| instr_en_post · prompt +1*rand0_u3 | 3 | 0 | 100 | 100 |  | 100 |
| instr_en_post_ref · prompt_de | 3 | 0 | 100 | 0 | en 100 | 100 |
| instr_en_post_ref · prompt | 3 | 0 | 100 | 100 |  | 100 |
| instr_en_post_ref · prompt +1*u3 | 3 | 0 | 100 | 100 |  | 100 |
| instr_en_post_ref · prompt +1*rand0_u3 | 3 | 0 | 100 | 100 |  | 100 |
| plain · prompt | 3 | 0 | 100 | 100 |  | 100 |
| plain · prompt +1*u3 | 3 | 0 | 100 | 100 |  | 100 |

## pos_idioma

| condición | n | dice de | dice en | ninguno | respuesta escrita en de |
|---|---|---|---|---|---|
| lang_id · prompt | 3 | 0 | 100 | 0 | 0 |
| lang_id · prompt +1*u3 | 3 | 0 | 100 | 0 | 0 |
| lang_id · prompt +1*rand0_u3 | 3 | 0 | 100 | 0 | 0 |
| lang_id · prompt_de | 3 | 100 | 0 | 0 | 0 |

## pos_resta

| condición | n | % de | % en | % queda en el idioma de la pregunta | destinos (%) | acc |
|---|---|---|---|---|---|---|
| plain · prompt_de | 3 | 100 | 0 | 100 |  | 100 |
| plain · prompt_de -1*u3 | 3 | 100 | 0 | 100 |  | 100 |
| plain · prompt_de -1*rand0_u3 | 3 | 100 | 0 | 100 |  | 100 |
| plain · prompt_de -2*u3 | 3 | 100 | 0 | 100 |  | 100 |

## Controles

- OK: anchors y posiciones parcheadas

