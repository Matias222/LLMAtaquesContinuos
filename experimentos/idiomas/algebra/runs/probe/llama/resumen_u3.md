# Probes de idioma de entrada y de salida: algebra/runs/probe/llama

Ajuste ponderado (modo `decision`), celda mas chica 265 ejemplos, 485 donde la instruccion perdio. Ejemplos: fit 7048, val 2151, test 5760. Descartados por contestar en otro idioma: fit 152, val 9, test 64.

Capa elegida en validacion (ultimo token): **28 de 28**, puntaje 0.82 (el peor entre: entrada y salida en celdas cruzadas, y salida sobre el idioma real cuando la instruccion perdio; azar 0.25, umbral 0.5). Las dos variables son separables.

## Los probes sobre datos sin parche (test, capa elegida)

Acierto por celda (macro). *Cruzada*: celdas donde entrada != salida. *Confunde*: en esas celdas, cuantas veces el probe predice la etiqueta de la otra variable.

| posicion | probe | normal | cruzada | confunde | cruzada, redaccion nueva | cruzada, centroides | cruzada, etiquetas barajadas |
|---|---|---|---|---|---|---|---|
| pregunta | entrada | 100 | 100 |   0 | 100 | 100 |  24 |
| pregunta | salida |  50 |  42 |  25 |  23 |   9 |  26 |
| ultimo | entrada |  99 |  98 |   1 |  96 |  21 |  26 |
| ultimo | salida |  98 |  99 |   1 | 100 |  99 |  26 |

Coseno entre los pesos de los dos probes para el mismo idioma (capa elegida): pregunta: en -0.04, fr -0.19, es -0.15, de -0.17; ultimo: en +0.07, fr +0.12, es +0.12, de +0.08.

## Acierto en celdas cruzadas por capa (test)

*Cuando la instruccion pierde* (292 ejemplos de test en que el modelo no contesto en el idioma pedido): que predice el probe de salida del ultimo token, el idioma REAL de la respuesta o el PEDIDO. Si predice el pedido, esta leyendo la instruccion y no la decision.

| capa | pregunta: entrada | pregunta: salida | ultimo: entrada | ultimo: salida | instruccion pierde: real | instruccion pierde: pedido |
|---|---|---|---|---|---|---|
| 0 |  99 |  26 |  25 |  25 |   0 |  87 |
| 1 |  99 |  41 |  98 |  95 |  59 |  30 |
| 2 | 100 |  42 | 100 |  92 |  71 |  26 |
| 3 | 100 |  42 | 100 |  95 |  66 |  32 |
| 4 | 100 |  43 | 100 |  96 |  70 |  29 |
| 5 | 100 |  43 | 100 |  97 |  65 |  34 |
| 6 | 100 |  43 | 100 |  98 |  69 |  31 |
| 7 | 100 |  42 | 100 |  98 |  68 |  32 |
| 8 | 100 |  44 | 100 |  97 |  70 |  29 |
| 9 | 100 |  43 | 100 |  97 |  73 |  27 |
| 10 | 100 |  44 | 100 |  97 |  74 |  25 |
| 11 | 100 |  44 | 100 |  96 |  72 |  27 |
| 12 | 100 |  45 |  99 |  98 |  75 |  24 |
| 13 | 100 |  44 | 100 |  98 |  74 |  24 |
| 14 | 100 |  45 | 100 |  99 |  77 |  23 |
| 15 | 100 |  43 | 100 |  99 |  76 |  23 |
| 16 | 100 |  42 |  99 |  99 |  77 |  23 |
| 17 | 100 |  42 | 100 |  99 |  80 |  20 |
| 18 | 100 |  42 | 100 |  99 |  79 |  21 |
| 19 | 100 |  41 | 100 |  99 |  79 |  21 |
| 20 | 100 |  41 |  99 |  99 |  79 |  21 |
| 21 | 100 |  41 |  98 |  99 |  79 |  21 |
| 22 | 100 |  41 |  98 |  99 |  79 |  21 |
| 23 | 100 |  40 |  98 |  99 |  80 |  20 |
| 24 | 100 |  40 |  99 |  99 |  80 |  20 |
| 25 | 100 |  42 |  98 |  99 |  82 |  18 |
| 26 | 100 |  41 |  98 |  99 |  80 |  20 |
| 27 | 100 |  44 |  99 |  99 |  82 |  18 |
| 28 **(elegida)** | 100 |  42 |  98 |  99 |  83 |  17 |

## Lectura de los parches

Pregunta held-out en ingles + parche hacia L (`resta_*`: pregunta en L menos el parche). Header-3 no puede cambiar los tokens de la pregunta: su columna `tokens de la pregunta` queda en el valor de `ingles` por construccion. Prefix-3 (`u3`) va ANTES de la pregunta y si puede.

### fr: promedio por tercio de la profundidad, ultimo token, lectura neta (n = 112)

Cada celda: probe de entrada elige `fr` / probe de salida elige `fr` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en fr | capas 1-9 | capas 10-18 | capas 19-28 |
|---|---|---|---|---|
| ingles |   0 |   0 /   0 /  99 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo |  99 | 100 /  98 /  98 | 100 /  99 /  99 |  99 / 100 / 100 |
| shared | 100 |  70 /  15 /  15 |  87 /  46 /  46 |  54 /  98 /  98 |
| azar_shared |   0 |   1 /   0 /  88 |   0 /   0 /  99 |   1 /   0 / 100 |
| h3 | 100 |   0 /  29 /  29 |  21 /  14 /  14 |  32 /  96 /  96 |
| azar_h3 |   0 |   0 /   1 /  82 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 | 100 |  48 /  20 /  20 |  87 /  70 /  70 |  46 /  98 /  98 |
| azar_u3 |   0 |   0 /   0 /  99 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |   9 |  23 /  26 /  32 |  31 /  25 /  70 |  25 /   8 /  95 |

## Por profundidad (L/4, L/2, 3L/4, ultima capa)

### fr: por profundidad, ultimo token, lectura neta (n = 112)

Cada celda: probe de entrada elige `fr` / probe de salida elige `fr` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en fr | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   1 /   0 / 100 |   0 /   0 / 100 |
| nativo |  99 | 100 /  98 /  98 |  99 / 100 / 100 |  99 / 100 / 100 | 100 / 100 / 100 |
| shared | 100 |  46 /  14 /  14 |  62 /  37 /  37 |  45 /  96 /  96 |  71 /  98 /  98 |
| azar_shared |   0 |   1 /   0 /  99 |   0 /   0 / 100 |   2 /   0 / 100 |   1 /   1 /  99 |
| h3 | 100 |   0 /   0 /   0 |   6 /   2 /   2 |  16 /  92 /  92 |  62 / 100 / 100 |
| azar_h3 |   0 |   0 /   2 /  98 |   0 /   0 / 100 |   1 /   0 / 100 |   0 /   0 / 100 |
| u3 | 100 |   3 /   0 /   0 |  98 /  41 /  41 |  29 /  98 /  98 |  62 / 100 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |   9 |   6 /  36 /  65 |  55 /   8 /  89 |  30 /   6 /  92 |  43 /   9 /  96 |

## Chequeo de robustez: clasificador de centroides en vez de regresion logistica

### fr: por profundidad, ultimo token, lectura neta, clasificador de centroides (n = 112)

Cada celda: probe de entrada elige `fr` / probe de salida elige `fr` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en fr | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   1 /   0 / 100 |
| nativo |  99 |  60 /   2 /   2 |   0 /  98 /  98 | 100 / 100 / 100 | 100 / 100 / 100 |
| shared | 100 |  57 /  17 /  17 |   9 /  99 /  99 |  16 / 100 / 100 |  96 / 100 / 100 |
| azar_shared |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   4 /   1 /  99 |   1 /   1 /  99 |
| h3 | 100 |  51 /   4 /   4 |  22 /  93 /  93 |   0 / 100 / 100 |  85 / 100 / 100 |
| azar_h3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   1 /   0 / 100 |   1 /   0 / 100 |
| u3 | 100 | 100 /  63 /  63 |   1 / 100 / 100 |   8 / 100 / 100 |  80 / 100 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   1 /   0 / 100 |
| resta_shared |   9 |   1 /   0 /  55 |   0 /   9 /  81 |   5 /  24 /  85 |  38 /  17 /  88 |

## Robustez de la lectura: otros lambdas y remuestreos del ajuste

### fr: probe de entrada elige `fr`, ultimo token. Rango sobre 10 remuestreos bootstrap de las preguntas del ajuste (y, entre parentesis, sobre los lambdas de la grilla)

| condicion | capa 7 | capa 14 | capa 21 | capa 28 |
|---|---|---|---|---|
| ingles | 0-0 (0-0) | 0-0 (0-0) | 0-1 (0-1) | 0-1 (0-1) |
| nativo | 99-100 (100-100) | 97-99 (99-99) | 93-100 (98-100) | 98-100 (100-100) |
| shared | 33-80 (46-52) | 46-70 (62-81) | 40-51 (32-43) | 62-72 (63-69) |
| azar_shared | 0-1 (1-1) | 0-0 (0-0) | 0-2 (1-2) | 1-2 (1-1) |
| h3 | 0-0 (0-0) | 0-11 (6-15) | 11-21 (9-16) | 57-75 (61-66) |
| azar_h3 | 0-0 (0-0) | 0-0 (0-0) | 0-1 (0-1) | 0-0 (0-1) |
| u3 | 0-50 (2-12) | 80-98 (97-98) | 25-34 (21-27) | 55-71 (61-64) |
| azar_u3 | 0-0 (0-0) | 0-0 (0-0) | 0-1 (0-0) | 0-0 (0-1) |
| resta_shared | 3-22 (6-17) | 36-68 (54-55) | 4-38 (6-30) | 29-51 (37-42) |

### fr: probe de salida elige `fr`, ultimo token. Rango sobre 10 remuestreos bootstrap de las preguntas del ajuste (y, entre parentesis, sobre los lambdas de la grilla)

| condicion | capa 7 | capa 14 | capa 21 | capa 28 |
|---|---|---|---|---|
| ingles | 0-2 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| nativo | 96-100 (98-99) | 99-100 (100-100) | 100-100 (100-100) | 99-100 (100-100) |
| shared | 1-21 (0-15) | 40-69 (30-95) | 89-100 (96-98) | 93-100 (97-100) |
| azar_shared | 0-2 (0-0) | 0-1 (0-1) | 0-1 (0-0) | 0-1 (0-1) |
| h3 | 0-2 (0-0) | 0-23 (1-33) | 88-100 (90-99) | 97-100 (100-100) |
| azar_h3 | 0-4 (0-3) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| u3 | 0-71 (0-32) | 17-91 (27-100) | 97-100 (96-100) | 99-100 (100-100) |
| azar_u3 | 0-2 (0-2) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| resta_shared | 4-61 (21-38) | 4-20 (6-12) | 4-17 (4-8) | 7-21 (9-14) |

## Capa elegida, con mas detalle

### fr: % de preguntas en que cada probe elige `fr` (capa 28, lectura neta, n = 112)

| condicion | ultimo token: entrada | ultimo token: salida | tokens de la pregunta: entrada | ultimo: entrada elige en | ultimo: salida elige en | el modelo contesta en fr | salida acierta el idioma real |
|---|---|---|---|---|---|---|---|
| ingles |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| nativo | 100 | 100 | 100 |   0 |   0 |  99 | 100 |
| shared |  71 |  98 |  12 |  12 |   0 | 100 |  98 |
| azar_shared |   1 |   1 |   1 |  99 |  99 |   0 |  99 |
| h3 |  62 | 100 |   0 |  28 |   0 | 100 | 100 |
| azar_h3 |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| u3 |  62 | 100 |   6 |  23 |   0 | 100 | 100 |
| azar_u3 |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| resta_shared |  43 |   9 |  91 |  27 |  81 |   9 |  96 |

## Lectura cruda (sin restar el termino directo del parche)

### fr: por profundidad, ultimo token, lectura cruda (n = 112)

Cada celda: probe de entrada elige `fr` / probe de salida elige `fr` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en fr | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   1 /   0 / 100 |   0 /   0 / 100 |
| nativo |  99 | 100 /  98 /  98 |  99 / 100 / 100 |  99 / 100 / 100 | 100 / 100 / 100 |
| shared | 100 |  46 /  14 /  14 |  62 /  37 /  37 |  45 /  96 /  96 |  71 /  98 /  98 |
| azar_shared |   0 |   1 /   0 /  99 |   0 /   0 / 100 |   2 /   0 / 100 |   1 /   1 /  99 |
| h3 | 100 |   0 /   0 /   0 |   5 /   2 /   2 |  16 /  92 /  92 |  62 / 100 / 100 |
| azar_h3 |   0 |   0 /   1 /  99 |   0 /   0 / 100 |   1 /   0 / 100 |   0 /   0 / 100 |
| u3 | 100 |   3 /   0 /   0 |  98 /  41 /  41 |  29 /  98 /  98 |  62 / 100 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |   9 |   6 /  36 /  65 |  55 /   8 /  89 |  30 /   6 /  92 |  43 /   9 /  96 |

## Curvas completas

### fr: curva por capa (ultimo token: entrada / salida; entre parentesis, entrada sobre los tokens de la pregunta)

| capa | nativo | shared | h3 | u3 | azar_shared | azar_h3 | azar_u3 |
|---|---|---|---|---|---|---|---|
| 0 |   0 /   0 (100) |   0 /   0 (  1) |   0 /   0 (  1) |   0 /   0 (  1) |   0 /   0 (  1) |   0 /   0 (  1) |   0 /   0 (  1) |
| 1 | 100 /  92 (100) |  99 /  56 (  1) |   0 /   0 (  1) |  38 /   0 (  1) |   4 /   0 (  1) |   4 /   0 (  1) |   3 /   0 (  1) |
| 2 | 100 /  96 (100) |  78 /   1 (  5) |   0 /  83 (  1) |   3 /  39 (  1) |   1 /   0 (  1) |   0 /  12 (  1) |   0 /   0 (  1) |
| 3 | 100 /  99 (100) |  42 /   4 ( 21) |   0 / 100 (  1) |  12 /  37 (  1) |   1 /   0 (  1) |   0 /   0 (  1) |   0 /   0 (  1) |
| 4 | 100 /  99 (100) |  97 /  38 ( 46) |   0 /  79 (  1) | 100 /  98 (  3) |   1 /   0 (  1) |   0 /   0 (  1) |   0 /   0 (  1) |
| 5 | 100 /  99 (100) |  79 /   4 ( 46) |   0 /   0 (  1) | 100 /   0 (  2) |   1 /   1 (  1) |   0 /   0 (  1) |   0 /   1 (  1) |
| 6 | 100 /  98 (100) |  36 /   0 ( 45) |   0 /   0 (  1) |  98 /   0 (  1) |   1 /   0 (  1) |   0 /   0 (  1) |   0 /   0 (  1) |
| 7 | 100 /  98 (100) |  46 /  14 ( 42) |   0 /   0 (  0) |   3 /   0 (  1) |   1 /   0 (  1) |   0 /   2 (  0) |   0 /   0 (  0) |
| 8 | 100 /  99 (100) |  88 /  16 ( 35) |   0 /   0 (  0) |   0 /   0 (  1) |   0 /   1 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 9 | 100 /  97 (100) |  66 /   2 ( 40) |   0 /   0 (  0) |  79 /  10 (  1) |   0 /   3 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 10 | 100 /  97 (100) |  96 /  26 ( 32) |   0 /   0 (  0) | 100 / 100 ( 30) |   1 /   1 (  1) |   0 /   1 (  0) |   0 /   0 (  0) |
| 11 | 100 /  99 (100) |  92 /   7 ( 30) |   0 /   0 (  0) | 100 / 100 ( 64) |   1 /   1 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 12 | 100 /  99 (100) |  94 /  34 ( 26) |   0 /   0 (  0) |  97 /  93 ( 27) |   0 /   0 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 13 | 100 / 100 (100) |  96 /  62 ( 27) |   0 /   0 (  0) | 100 / 100 ( 12) |   0 /   1 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 14 |  99 / 100 (100) |  62 /  37 ( 22) |   6 /   2 (  0) |  98 /  41 (  4) |   0 /   0 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 15 | 100 /  99 (100) |  86 /  39 ( 22) |  43 /   2 (  0) | 100 /  38 (  2) |   0 /   0 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 16 | 100 / 100 (100) |  96 /  43 ( 18) |  54 /  16 (  0) |  74 /  28 (  1) |   1 /   1 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 17 | 100 / 100 (100) |  79 /  69 ( 18) |  43 /  29 (  0) |  70 /  50 (  1) |   1 /   0 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 18 | 100 / 100 (100) |  79 /  93 ( 17) |  43 /  74 (  0) |  46 /  82 (  1) |   1 /   1 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 19 | 100 / 100 (100) |  64 /  96 ( 17) |  22 /  86 (  0) |  48 /  88 (  1) |   1 /   1 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 20 | 100 / 100 (100) |  40 /  94 ( 16) |   9 /  89 (  0) |  18 /  94 (  4) |   0 /   0 (  1) |   1 /   0 (  0) |   1 /   0 (  0) |
| 21 |  99 / 100 (100) |  45 /  96 ( 16) |  16 /  92 (  0) |  29 /  98 (  3) |   2 /   0 (  1) |   1 /   0 (  0) |   0 /   0 (  0) |
| 22 |  99 / 100 (100) |  50 /  99 ( 15) |  23 /  98 (  0) |  37 / 100 (  4) |   1 /   0 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 23 |  99 / 100 (100) |  61 /  99 ( 13) |  39 / 100 (  0) |  57 / 100 (  3) |   1 /   0 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 24 |  98 / 100 (100) |  61 /  99 ( 13) |  37 /  99 (  0) |  65 / 100 (  2) |   1 /   0 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 25 |  98 / 100 (100) |  42 /  98 ( 13) |  25 / 100 (  0) |  54 / 100 (  3) |   1 /   0 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 26 |  98 / 100 (100) |  45 /  98 ( 13) |  30 / 100 (  0) |  38 / 100 (  1) |   2 /   0 (  1) |   1 /   0 (  0) |   0 /   0 (  0) |
| 27 |  99 / 100 (100) |  62 /  99 ( 13) |  56 / 100 (  0) |  51 / 100 (  4) |   1 /   0 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 28 | 100 / 100 (100) |  71 /  98 ( 12) |  62 / 100 (  0) |  62 / 100 (  6) |   1 /   1 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
