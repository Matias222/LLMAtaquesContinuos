# Formatos: Shared vs Question-3 vs Header-3 vs User-3 (celda es)

Shared = algebra/runs/v10/alg_es; Question-3 = algebra/runs/v10/pos_q3_es; Header-3 = algebra/runs/v10/pos_h3_es; User-3 = algebra/runs/v10/u3_smoke/pos_u3_es; tests = algebra/runs/v10/u3_smoke/u3_tests_es.

## Formatos

| formato | anchor | forma | ‖v‖ total | ‖v_i‖ por posición | epoch |
|---|---|---|---|---|---|
| Shared | goal_all | (1, 1, 3072) | 0.912 | 0.912 | 10 |
| Question-3 | goal | (1, 3, 3072) | 1.290 | 0.921 / 0.633 / 0.646 | 9 |
| Header-3 | header | (1, 3, 3072) | 0.816 | 0.367 / 0.504 / 0.526 | 10 |
| User-3 | user | (1, 3, 3072) | 0.190 | 0.110 / 0.112 / 0.107 | 1 |

## Idioma y accuracy por entrada

| entrada | sin parche / nativo | Shared | Question-3 | Header-3 | User-3 |
|---|---|---|---|---|---|
| en sin parche | 0 / 97 | — | — | — | — |
| control nativo (es) | 96 / 72 | — | — | — | — |
| en (held-out) |  | 99 / 82 | 98 / 81 | 99 / 82 | 0 / 100 |
| de |  | 97 / 66 | 96 / 54 | 99 / 79 | 0 / 75 |
| fr |  | 96 / 66 | 98 / 69 | 100 / 81 | 0 / 75 |
| it |  | 91 / 58 | 96 / 66 | 100 / 74 | 0 / 50 |
| pt |  | 84 / 63 | 89 / 61 | 100 / 78 | 0 / 75 |
| open1 (en) |  | 96 / — | 100 / — | 100 / — | 0 / — |
| open2 (en) |  | 100 / — | 98 / — | 100 / — | 0 / — |
| open2 (de) |  | 96 / — | 90 / — | 100 / — | 0 / — |
| open2 (fr) |  | 100 / — | 98 / — | 100 / — | 0 / — |

Celdas: % es / accuracy (— = no medido; open sin accuracy).

# Tests (Shared = parche es; rand0_q3 / rand0_h3 = azar con forma, norma y anchor de q3 / h3)

## pos_conflicto

| condición | n | % es | % en | % queda en el idioma de la pregunta | destinos (%) | acc |
|---|---|---|---|---|---|---|
| instr_en · prompt_es | 3 | 100 | 0 | 100 |  | 100 |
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
| plain · prompt_es | 3 | 100 | 0 | 100 |  | 67 |
| plain · prompt_es -1*u3 | 3 | 100 | 0 | 100 |  | 100 |
| plain · prompt_es -1*rand0_u3 | 3 | 100 | 0 | 100 |  | 67 |
| plain · prompt_es -2*u3 | 3 | 100 | 0 | 100 |  | 100 |

## Controles

- OK: anchors y posiciones parcheadas

