# Probes de idioma de entrada y de salida: algebra/runs/probe/llama_piloto

Ajuste balanceado: 124 ejemplos por celda (16 celdas). Ejemplos: fit 3535, val 2151, test 2070. Descartados por contestar en otro idioma: fit 65, val 9, test 10.

Capa elegida en validacion (ultimo token): **8 de 28**, puntaje 0.99 (el peor de los dos probes en celdas cruzadas; azar 0.25, umbral 0.5). Las dos variables son separables.

## Los probes sobre datos sin parche (test, capa elegida)

Acierto por celda (macro). *Cruzada*: celdas donde entrada != salida. *Confunde*: en esas celdas, cuantas veces el probe predice la etiqueta de la otra variable.

| posicion | probe | normal | cruzada | confunde | cruzada, redaccion nueva | cruzada, centroides | cruzada, etiquetas barajadas |
|---|---|---|---|---|---|---|---|
| pregunta | entrada | 100 | 100 |   0 | 100 | 100 |  27 |
| pregunta | salida |  39 |  45 |  18 |  25 |  39 |  26 |
| ultimo | entrada | 100 | 100 |   0 | 100 |  87 |  25 |
| ultimo | salida |  94 |  99 |   1 |  99 |  93 |  25 |

Coseno entre los pesos de los dos probes para el mismo idioma (capa elegida): pregunta: en -0.00, fr +0.03, es +0.02, de +0.03; ultimo: en -0.03, fr +0.03, es +0.02, de +0.05.

## Acierto en celdas cruzadas por capa (test)

*Cuando la instruccion pierde* (105 ejemplos de test en que el modelo no contesto en el idioma pedido): que predice el probe de salida del ultimo token, el idioma REAL de la respuesta o el PEDIDO. Si predice el pedido, esta leyendo la instruccion y no la decision.

| capa | pregunta: entrada | pregunta: salida | ultimo: entrada | ultimo: salida | instruccion pierde: real | instruccion pierde: pedido |
|---|---|---|---|---|---|---|
| 0 |  99 |  26 |  25 |  25 |   0 |  92 |
| 1 | 100 |  42 | 100 |  97 |  35 |  55 |
| 2 | 100 |  44 | 100 |  90 |  52 |  43 |
| 3 | 100 |  46 | 100 |  94 |  55 |  43 |
| 4 | 100 |  46 | 100 |  99 |  51 |  49 |
| 5 | 100 |  45 | 100 |  99 |  54 |  46 |
| 6 | 100 |  46 | 100 |  99 |  60 |  39 |
| 7 | 100 |  45 | 100 |  99 |  60 |  40 |
| 8 **(elegida)** | 100 |  45 | 100 |  99 |  60 |  40 |
| 9 | 100 |  45 |  99 |  99 |  52 |  48 |
| 10 | 100 |  44 |  99 |  99 |  64 |  36 |
| 11 | 100 |  43 | 100 |  99 |  63 |  37 |
| 12 | 100 |  43 |  99 |  99 |  65 |  35 |
| 13 | 100 |  43 |  97 |  98 |  64 |  34 |
| 14 | 100 |  44 |  99 |  99 |  74 |  26 |
| 15 | 100 |  41 |  99 | 100 |  71 |  27 |
| 16 | 100 |  41 |  98 | 100 |  75 |  24 |
| 17 | 100 |  40 |  99 | 100 |  76 |  24 |
| 18 | 100 |  39 |  98 | 100 |  78 |  22 |
| 19 | 100 |  39 |  98 | 100 |  77 |  23 |
| 20 | 100 |  40 |  97 | 100 |  77 |  23 |
| 21 | 100 |  39 |  97 | 100 |  76 |  24 |
| 22 | 100 |  40 |  98 | 100 |  77 |  23 |
| 23 | 100 |  39 |  97 | 100 |  77 |  23 |
| 24 | 100 |  42 |  98 | 100 |  75 |  25 |
| 25 | 100 |  42 |  98 | 100 |  75 |  25 |
| 26 | 100 |  42 |  96 | 100 |  75 |  25 |
| 27 | 100 |  44 |  97 | 100 |  75 |  25 |
| 28 | 100 |  43 |  96 | 100 |  78 |  22 |
