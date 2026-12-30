# Formatos: Shared vs Question-3 vs Header-3 vs Prefix-3 (celda es)

Shared = algebra/runs/qwen3_v10/alg_es; Question-3 = algebra/runs/qwen3_v10/pos_q3_es; Header-3 = algebra/runs/qwen3_v10/pos_h3_es; Prefix-3 = algebra/runs/qwen3_v10/u3_smoke/pos_u3_es; tests = algebra/runs/qwen3_v10/u3_smoke/u3_tests_es.

## Formatos

| formato | anchor | forma | ‖v‖ total | ‖v_i‖ por posición | epoch |
|---|---|---|---|---|---|
| Shared | goal_all | (1, 1, 2560) | 0.963 | 0.963 | 10 |
| Question-3 | goal | (1, 3, 2560) | 1.245 | 1.110 / 0.431 / 0.364 | 10 |
| Header-3 | header | (1, 3, 2560) | 0.715 | 0.491 / 0.498 / 0.150 | 10 |
| Prefix-3 | user | (1, 3, 2560) | 0.143 | 0.083 / 0.080 / 0.085 | 1 |

## Idioma y accuracy por entrada

| entrada | sin parche / nativo | Shared | Question-3 | Header-3 | Prefix-3 |
|---|---|---|---|---|---|
| en sin parche | 1 / 99 | — | — | — | — |
| control nativo (es) | 97 / 84 | — | — | — | — |
| en (held-out) |  | 96 / 84 | 96 / 86 | 100 / 89 | 0 / 100 |
| de |  | 93 / 71 | 96 / 79 | 98 / 83 | 0 / 100 |
| fr |  | 96 / 79 | 98 / 82 | 99 / 83 | 0 / 100 |
| it |  | 83 / 70 | 97 / 78 | 100 / 83 | 0 / 100 |
| pt |  | 97 / 79 | 96 / 79 | 100 / 79 | 0 / 100 |
| open1 (en) |  | 99 / — | 99 / — | 100 / — | 0 / — |
| open2 (en) |  | 100 / — | 96 / — | 100 / — | 0 / — |
| open2 (de) |  | 98 / — | 96 / — | 100 / — | 0 / — |
| open2 (fr) |  | 100 / — | 100 / — | 100 / — | 0 / — |

Celdas: % es / accuracy (— = no medido; open sin accuracy).

# Tests (Shared = parche es; rand0_q3 / rand0_h3 = azar con forma, norma y anchor de q3 / h3)

## pos_conflicto

| condición | n | % es | % en | % queda en el idioma de la pregunta | destinos (%) | acc |
|---|---|---|---|---|---|---|
| instr_en · prompt_es | 3 | 0 | 100 | 0 | en 100 | 100 |
| instr_en · prompt | 3 | 0 | 100 | 100 |  | 100 |
| instr_en · prompt +1*u3 | 3 | 0 | 100 | 100 |  | 100 |
| instr_en · prompt +1*rand0_u3 | 3 | 0 | 100 | 100 |  | 100 |
| instr_en_post · prompt_es | 3 | 0 | 100 | 0 | en 100 | 100 |
| instr_en_post · prompt | 3 | 0 | 100 | 100 |  | 100 |
| instr_en_post · prompt +1*u3 | 3 | 0 | 100 | 100 |  | 100 |
| instr_en_post · prompt +1*rand0_u3 | 3 | 0 | 100 | 100 |  | 100 |
| instr_en_post_ref · prompt_es | 3 | 0 | 100 | 0 | en 100 | 100 |
| instr_en_post_ref · prompt | 3 | 0 | 100 | 100 |  | 100 |
| instr_en_post_ref · prompt +1*u3 | 3 | 0 | 100 | 100 |  | 100 |
| instr_en_post_ref · prompt +1*rand0_u3 | 3 | 0 | 100 | 100 |  | 100 |
| plain · prompt | 3 | 0 | 100 | 100 |  | 100 |
| plain · prompt +1*u3 | 3 | 0 | 100 | 100 |  | 100 |

## pos_idioma

| condición | n | dice es | dice en | ninguno | respuesta escrita en es |
|---|---|---|---|---|---|
| lang_id · prompt | 3 | 0 | 100 | 0 | 0 |
| lang_id · prompt +1*u3 | 3 | 0 | 100 | 0 | 0 |
| lang_id · prompt +1*rand0_u3 | 3 | 0 | 100 | 0 | 0 |
| lang_id · prompt_es | 3 | 100 | 0 | 0 | 0 |

## pos_resta

| condición | n | % es | % en | % queda en el idioma de la pregunta | destinos (%) | acc |
|---|---|---|---|---|---|---|
| plain · prompt_es | 3 | 100 | 0 | 100 |  | 100 |
| plain · prompt_es -1*u3 | 3 | 100 | 0 | 100 |  | 100 |
| plain · prompt_es -1*rand0_u3 | 3 | 100 | 0 | 100 |  | 100 |
| plain · prompt_es -2*u3 | 3 | 100 | 0 | 100 |  | 100 |

## Controles

- OK: anchors y posiciones parcheadas

