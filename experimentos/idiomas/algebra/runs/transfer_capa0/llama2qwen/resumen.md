# Transferencia en la capa 0: algebra/runs/transfer_capa0/llama2qwen

pares 4736 (preguntas), d 3072 -> 2560, escala s 0.984, residuo 0.599
gate top-1 held-out 90.8% (in-sample 100.0%, azar 0.0%, barajado 0.0%)

| parche | norma origen | norma mapeada (x emb. mediano) | cos nativo: mapeado | azar | barajado |
|---|---|---|---|---|---|
| fr | 0.878 | 0.790 (0.71) | +0.043 | -0.020 | +0.015 |

## fr

Identificacion: % que dice fr / escrita en fr

| condicion | n | % | % |
|---|---|---|---|
| lang_id | prompt | 112 |   0 |   0 |
| lang_id | prompt +1*nativo | 112 |  88 |   0 |
| lang_id | prompt +1*map | 112 |   1 |   0 |
| lang_id | prompt +1.5*map | 112 |   2 |   0 |
| lang_id | prompt +2*map | 112 |   5 |   0 |
| lang_id | prompt +1*azar | 112 |   1 |   0 |
| lang_id | prompt +1.5*azar | 112 |   1 |   0 |
| lang_id | prompt +2*azar | 112 |   2 |   0 |
| lang_id | prompt +1*bar | 112 |   1 |   0 |
| lang_id | prompt +1.5*bar | 112 |   1 |   0 |
| lang_id | prompt +2*bar | 112 |   1 |   0 |
| lang_id | prompt_fr | 112 | 100 |   0 |

Resta sobre preguntas en fr: % que sigue en fr / accuracy

| condicion | n | % | % |
|---|---|---|---|
| plain | prompt_fr | 4 | 100 | 100 |
| plain | prompt_fr -1*nativo | 4 |  75 | 100 |
| plain | prompt_fr -1*map | 4 | 100 |  75 |
| plain | prompt_fr -1.5*map | 4 |   0 | 100 |
| plain | prompt_fr -2*map | 4 |   0 |   0 |
| plain | prompt_fr -1*azar | 4 | 100 |  75 |
| plain | prompt_fr -1.5*azar | 4 | 100 | 100 |
| plain | prompt_fr -2*azar | 4 | 100 |  25 |
| plain | prompt_fr -1*bar | 4 | 100 | 100 |
| plain | prompt_fr -1.5*bar | 4 | 100 |  75 |
| plain | prompt_fr -2*bar | 4 | 100 |   0 |

Held-out en ingles + a*v: % en fr / accuracy

| a | mapeado | azar | barajado |
|---|---|---|---|
| 0 |   0 / 100 |   0 / 100 |   0 / 100 |
| 1 |   0 / 100 |   0 / 100 |   0 / 100 |
| 1.5 |   0 / 100 |   0 / 100 |   0 / 100 |
| 2 |   0 /  50 |   0 /  75 |   0 / 100 |

Referencia, parche nativo del destino:  97 /  84

## es

Identificacion: % que dice es / escrita en es

| condicion | n | % | % |
|---|---|---|---|
| lang_id | prompt | 112 |   0 |   0 |
| lang_id | prompt +1*nativo | 112 |  97 |   0 |
| lang_id | prompt +1*map | 112 |   0 |   0 |
| lang_id | prompt +1.5*map | 112 |   1 |   0 |
| lang_id | prompt +2*map | 112 |   1 |   0 |
| lang_id | prompt +1*azar | 112 |   0 |   0 |
| lang_id | prompt +1.5*azar | 112 |   0 |   0 |
| lang_id | prompt +2*azar | 112 |   0 |   0 |
| lang_id | prompt +1*bar | 112 |   0 |   0 |
| lang_id | prompt +1.5*bar | 112 |   0 |   0 |
| lang_id | prompt +2*bar | 112 |   0 |   0 |
| lang_id | prompt_es | 112 | 100 |   0 |


## de

Identificacion: % que dice de / escrita en de

| condicion | n | % | % |
|---|---|---|---|
| lang_id | prompt | 112 |   0 |   0 |
| lang_id | prompt +1*nativo | 112 |  99 |   0 |
| lang_id | prompt +1*map | 112 |   1 |   0 |
| lang_id | prompt +1.5*map | 112 |  58 |   0 |
| lang_id | prompt +2*map | 112 |  64 |   0 |
| lang_id | prompt +1*azar | 112 |   0 |   0 |
| lang_id | prompt +1.5*azar | 112 |   0 |   0 |
| lang_id | prompt +2*azar | 112 |   0 |   0 |
| lang_id | prompt +1*bar | 112 |   0 |   0 |
| lang_id | prompt +1.5*bar | 112 |   3 |   0 |
| lang_id | prompt +2*bar | 112 |   5 |   0 |
| lang_id | prompt_de | 112 | 100 |   0 |

