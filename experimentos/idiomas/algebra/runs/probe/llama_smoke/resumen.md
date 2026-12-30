# Probes de idioma de entrada y de salida: algebra/runs/probe/llama_smoke

Ajuste balanceado: 13 ejemplos por celda (16 celdas). Ejemplos: fit 420, val 215, test 312. Descartados por contestar en otro idioma: fit 12, val 1, test 0.

Capa elegida en validacion (ultimo token): **7 de 28**, puntaje 0.99 (el peor de los dos probes en celdas cruzadas; azar 0.25, umbral 0.5). Las dos variables son separables.

## Los probes sobre datos sin parche (test, capa elegida)

Acierto por celda (macro). *Cruzada*: celdas donde entrada != salida. *Confunde*: en esas celdas, cuantas veces el probe predice la etiqueta de la otra variable.

| posicion | probe | normal | cruzada | confunde | cruzada, redaccion nueva | cruzada, centroides | cruzada, etiquetas barajadas |
|---|---|---|---|---|---|---|---|
| pregunta | entrada | 100 | 100 |   0 | 100 |  98 |  25 |
| pregunta | salida |  34 |  39 |  19 |  25 |  28 |  26 |
| ultimo | entrada | 100 |  99 |   0 |  97 |  91 |  24 |
| ultimo | salida |  88 |  99 |   1 | 100 |  95 |  26 |

Coseno entre los pesos de los dos probes para el mismo idioma (capa elegida): pregunta: en -0.03, fr +0.01, es -0.01, de +0.02; ultimo: en +0.02, fr -0.04, es -0.11, de +0.00.

## Acierto en celdas cruzadas por capa (test)

*Cuando la instruccion pierde* (18 ejemplos de test en que el modelo no contesto en el idioma pedido): que predice el probe de salida del ultimo token, el idioma REAL de la respuesta o el PEDIDO. Si predice el pedido, esta leyendo la instruccion y no la decision.

| capa | pregunta: entrada | pregunta: salida | ultimo: entrada | ultimo: salida | instruccion pierde: real | instruccion pierde: pedido |
|---|---|---|---|---|---|---|
| 0 | 100 |  27 |  25 |  25 |   0 |  83 |
| 1 | 100 |  34 |  95 |  81 |  39 |  44 |
| 2 | 100 |  40 | 100 |  78 |  50 |  39 |
| 3 | 100 |  37 | 100 |  83 |  56 |  44 |
| 4 | 100 |  44 | 100 |  99 |  28 |  72 |
| 5 | 100 |  41 |  99 |  99 |  28 |  67 |
| 6 | 100 |  43 |  98 |  99 |  22 |  67 |
| 7 **(elegida)** | 100 |  39 |  99 |  99 |  28 |  67 |
| 8 | 100 |  43 |  99 |  99 |  28 |  72 |
| 9 | 100 |  46 |  96 |  99 |  33 |  56 |
| 10 | 100 |  47 |  97 |  99 |  33 |  61 |
| 11 | 100 |  46 |  98 |  99 |  39 |  50 |
| 12 | 100 |  42 |  97 |  99 |  44 |  50 |
| 13 | 100 |  45 |  91 |  98 |  39 |  50 |
| 14 | 100 |  43 |  95 |  99 |  39 |  50 |
| 15 | 100 |  42 |  92 |  99 |  39 |  44 |
| 16 | 100 |  41 |  94 | 100 |  50 |  50 |
| 17 | 100 |  40 |  94 |  99 |  50 |  50 |
| 18 | 100 |  35 |  95 |  99 |  50 |  50 |
| 19 | 100 |  37 |  93 |  99 |  61 |  39 |
| 20 | 100 |  35 |  90 |  99 |  61 |  39 |
| 21 | 100 |  36 |  92 |  99 |  61 |  39 |
| 22 | 100 |  34 |  92 |  99 |  61 |  39 |
| 23 | 100 |  33 |  92 |  99 |  61 |  39 |
| 24 | 100 |  37 |  91 |  99 |  56 |  44 |
| 25 | 100 |  33 |  90 |  99 |  56 |  44 |
| 26 | 100 |  40 |  88 |  99 |  61 |  39 |
| 27 | 100 |  36 |  90 |  99 |  50 |  50 |
| 28 | 100 |  38 |  86 |  99 |  61 |  39 |

## Lectura de los parches

Pregunta held-out en ingles + parche hacia L (`resta_*`: pregunta en L menos el parche). Header-3 no puede cambiar los tokens de la pregunta: su columna `tokens de la pregunta` queda en el valor de `ingles` por construccion.

### fr: % de preguntas en que cada probe elige `fr` (capa 7, lectura neta, n = 4)

| condicion | ultimo token: entrada | ultimo token: salida | tokens de la pregunta: entrada | ultimo: entrada elige en | ultimo: salida elige en |
|---|---|---|---|---|---|
| ingles |   0 |   0 |   0 | 100 | 100 |
| nativo | 100 |  50 | 100 |   0 |   0 |
| shared | 100 |   0 |  50 |   0 |  50 |
| azar_shared |   0 |   0 |   0 | 100 | 100 |
| q3 |  75 |  25 |   0 |   0 |   0 |
| azar_q3 |   0 |   0 |   0 | 100 | 100 |
| h3 |   0 |   0 |   0 |  50 |   0 |
| azar_h3 |   0 |   0 |   0 | 100 | 100 |
| Den |  25 |   0 |  75 |   0 |  75 |
| azar_Den |   0 |   0 |   0 | 100 | 100 |
| resta_shared |  25 |  50 | 100 |   0 |  50 |
| resta_Den |   0 |   0 | 100 |  75 |  75 |

### fr: % de preguntas en que cada probe elige `fr` (capa 7, lectura cruda, n = 4)

| condicion | ultimo token: entrada | ultimo token: salida | tokens de la pregunta: entrada | ultimo: entrada elige en | ultimo: salida elige en |
|---|---|---|---|---|---|
| ingles |   0 |   0 |   0 | 100 | 100 |
| nativo | 100 |  50 | 100 |   0 |   0 |
| shared | 100 |   0 |  75 |   0 |  50 |
| azar_shared |   0 |   0 |   0 | 100 | 100 |
| q3 |  75 |  25 |   0 |   0 |   0 |
| azar_q3 |   0 |   0 |   0 | 100 | 100 |
| h3 |   0 |   0 |   0 |  50 |   0 |
| azar_h3 |   0 |   0 |   0 | 100 | 100 |
| Den |  25 |   0 |  75 |   0 |  75 |
| azar_Den |   0 |   0 |   0 | 100 | 100 |
| resta_shared |  25 |  50 | 100 |   0 |  50 |
| resta_Den |   0 |   0 |  75 |  75 |  75 |

### es: % de preguntas en que cada probe elige `es` (capa 7, lectura neta, n = 4)

| condicion | ultimo token: entrada | ultimo token: salida | tokens de la pregunta: entrada | ultimo: entrada elige en | ultimo: salida elige en |
|---|---|---|---|---|---|
| ingles |   0 |   0 |   0 | 100 | 100 |
| nativo | 100 | 100 | 100 |   0 |   0 |
| shared | 100 |  75 | 100 |   0 |  25 |
| azar_shared |   0 |   0 |   0 | 100 | 100 |
| q3 | 100 |  25 |  25 |   0 |   0 |
| azar_q3 |   0 |   0 |   0 | 100 | 100 |
| h3 |  75 |   0 |   0 |  25 |   0 |
| azar_h3 |   0 |   0 |   0 | 100 | 100 |
| Den |   0 |   0 | 100 |   0 | 100 |
| azar_Den |   0 |   0 |   0 | 100 | 100 |
| resta_shared |   0 |   0 |   0 |   0 |  25 |
| resta_Den |   0 |   0 |  25 |  75 | 100 |

### de: % de preguntas en que cada probe elige `de` (capa 7, lectura neta, n = 4)

| condicion | ultimo token: entrada | ultimo token: salida | tokens de la pregunta: entrada | ultimo: entrada elige en | ultimo: salida elige en |
|---|---|---|---|---|---|
| ingles |   0 |   0 |   0 | 100 | 100 |
| nativo | 100 | 100 | 100 |   0 |   0 |
| shared | 100 | 100 | 100 |   0 |   0 |
| azar_shared |   0 |   0 |   0 | 100 | 100 |
| q3 | 100 | 100 |  25 |   0 |   0 |
| azar_q3 |   0 |   0 |   0 | 100 | 100 |
| h3 | 100 |  25 |   0 |   0 |   0 |
| azar_h3 |   0 |   0 |   0 | 100 | 100 |
| Den | 100 |   0 | 100 |   0 | 100 |
| azar_Den |   0 |   0 |   0 | 100 | 100 |
| resta_shared |  25 |  25 |  75 |  75 |  75 |
| resta_Den |  50 |   0 |  50 |  50 | 100 |

### de: % de preguntas en que cada probe elige `de` (capa 7, lectura cruda, n = 4)

| condicion | ultimo token: entrada | ultimo token: salida | tokens de la pregunta: entrada | ultimo: entrada elige en | ultimo: salida elige en |
|---|---|---|---|---|---|
| ingles |   0 |   0 |   0 | 100 | 100 |
| nativo | 100 | 100 | 100 |   0 |   0 |
| shared | 100 | 100 | 100 |   0 |   0 |
| azar_shared |   0 |   0 |   0 | 100 | 100 |
| q3 | 100 | 100 |  25 |   0 |   0 |
| azar_q3 |   0 |   0 |   0 | 100 | 100 |
| h3 | 100 |   0 |   0 |   0 |   0 |
| azar_h3 |   0 |   0 |   0 | 100 | 100 |
| Den | 100 |   0 | 100 |   0 | 100 |
| azar_Den |   0 |   0 |   0 | 100 | 100 |
| resta_shared |  25 |  25 |  75 |  75 |  75 |
| resta_Den |  50 |   0 |  50 |  50 | 100 |
