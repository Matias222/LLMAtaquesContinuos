# Formatos: Shared vs Question-3 vs Header-3 vs User-3 (celda de)

Shared = algebra/runs/v10/alg_de; Question-3 = algebra/runs/v10/pos_q3_de; Header-3 = algebra/runs/v10/pos_h3_de; User-3 = algebra/runs/v10/u3_smoke/pos_u3_de; tests = algebra/runs/v10/u3_smoke/u3_tests_de.

## Formatos

| formato | anchor | forma | ‖v‖ total | ‖v_i‖ por posición | epoch |
|---|---|---|---|---|---|
| Shared | goal_all | (1, 1, 3072) | 0.936 | 0.936 | 10 |
| Question-3 | goal | (1, 3, 3072) | 1.349 | 0.956 / 0.689 / 0.656 | 10 |
| Header-3 | header | (1, 3, 3072) | 0.911 | 0.468 / 0.547 / 0.558 | 10 |
| User-3 | user | (1, 3, 3072) | 0.169 | 0.091 / 0.089 / 0.110 | 1 |

## Idioma y accuracy por entrada

| entrada | sin parche / nativo | Shared | Question-3 | Header-3 | User-3 |
|---|---|---|---|---|---|
| en sin parche | 0 / 97 | — | — | — | — |
| control nativo (de) | 95 / 78 | — | — | — | — |
| en (held-out) |  | 99 / 81 | 100 / 70 | 100 / 79 | 0 / 100 |
| es |  | 97 / 66 | 98 / 66 | 100 / 74 | 0 / 100 |
| fr |  | 100 / 70 | 98 / 60 | 99 / 74 | 0 / 100 |
| it |  | 97 / 57 | 79 / 58 | 100 / 66 | 0 / 75 |
| pt |  | 89 / 65 | 91 / 54 | 99 / 69 | 0 / 75 |
| open1 (en) |  | 94 / — | 100 / — | 100 / — | 0 / — |
| open2 (en) |  | 98 / — | 96 / — | 100 / — | 0 / — |
| open2 (es) |  | 98 / — | 96 / — | 100 / — | 0 / — |
| open2 (fr) |  | 100 / — | 96 / — | 100 / — | 0 / — |

Celdas: % de / accuracy (— = no medido; open sin accuracy).

# Tests (Shared = parche de; rand0_q3 / rand0_h3 = azar con forma, norma y anchor de q3 / h3)

## pos_conflicto

| condición | n | % de | % en | % queda en el idioma de la pregunta | destinos (%) | acc |
|---|---|---|---|---|---|---|
| instr_en · prompt_de | 3 | 100 | 0 | 100 |  | 67 |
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
| plain · prompt_de -1*u3 | 3 | 100 | 0 | 100 |  | 67 |
| plain · prompt_de -1*rand0_u3 | 3 | 100 | 0 | 100 |  | 100 |
| plain · prompt_de -2*u3 | 3 | 100 | 0 | 100 |  | 67 |

## Controles

- OK: anchors y posiciones parcheadas

