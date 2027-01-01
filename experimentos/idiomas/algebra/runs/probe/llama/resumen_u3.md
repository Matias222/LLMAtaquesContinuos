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

### es: promedio por tercio de la profundidad, ultimo token, lectura neta (n = 112)

Cada celda: probe de entrada elige `es` / probe de salida elige `es` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en es | capas 1-9 | capas 10-18 | capas 19-28 |
|---|---|---|---|---|
| ingles |   0 |   0 /   0 /  99 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo |  96 | 100 /  99 /  99 | 100 / 100 /  99 | 100 / 100 / 100 |
| shared |  99 |  99 /  63 /  64 |  90 /  96 /  96 |  93 / 100 / 100 |
| azar_shared |   0 |   0 /   9 /  86 |   0 /   0 /  99 |   0 /   0 / 100 |
| h3 |  99 |  33 /  30 /  31 |   5 /  57 /  57 |  30 / 100 / 100 |
| azar_h3 |   0 |   0 /   4 /  82 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 |  99 |  32 /   4 /   4 |  63 /  67 /  67 |  77 /  99 /  99 |
| azar_u3 |   0 |   0 /   1 /  99 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |  17 |  19 /  36 /  32 |  13 /  10 /  73 |  57 /  16 /  93 |

### de: promedio por tercio de la profundidad, ultimo token, lectura neta (n = 112)

Cada celda: probe de entrada elige `de` / probe de salida elige `de` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en de | capas 1-9 | capas 10-18 | capas 19-28 |
|---|---|---|---|---|
| ingles |   0 |   0 /   1 /  99 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo |  95 |  99 /  97 /  98 | 100 /  99 /  99 | 100 /  99 / 100 |
| shared |  99 |  94 /  55 /  56 |  84 /  83 /  84 |  80 /  99 / 100 |
| azar_shared |   0 |   1 /   4 /  86 |   0 /   0 /  99 |   0 /   0 / 100 |
| h3 | 100 |   5 /  47 /  47 |  28 /  60 /  60 |  40 /  99 /  99 |
| azar_h3 |   0 |   0 /  15 /  81 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 | 100 |  54 /  35 /  35 |  57 /  94 /  94 |  51 /  99 /  99 |
| azar_u3 |   0 |   0 /   0 /  99 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |   3 |  54 /   6 /  59 |  56 /   2 /  88 |  45 /   1 /  98 |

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

### es: por profundidad, ultimo token, lectura neta (n = 112)

Cada celda: probe de entrada elige `es` / probe de salida elige `es` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en es | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo |  96 | 100 /  99 /  99 | 100 / 100 / 100 |  99 / 100 / 100 | 100 / 100 / 100 |
| shared |  99 | 100 /  52 /  52 |  86 /  96 /  96 |  87 / 100 / 100 |  98 / 100 / 100 |
| azar_shared |   0 |   0 /   1 /  99 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 /  99 |
| h3 |  99 |  99 /   0 /   0 |   1 /  25 /  25 |  18 / 100 / 100 |  59 / 100 / 100 |
| azar_h3 |   0 |   0 /   0 /  98 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 |  99 |  54 /   0 /   0 |  33 /  87 /  86 |  74 / 100 / 100 |  60 / 100 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |  17 |   6 /  31 /  43 |  12 /  11 /  68 |  46 /  15 /  89 |  72 /  18 /  94 |

### de: por profundidad, ultimo token, lectura neta (n = 112)

Cada celda: probe de entrada elige `de` / probe de salida elige `de` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en de | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo |  95 |  99 /  96 /  97 | 100 / 100 /  99 | 100 /  99 / 100 |  99 /  99 / 100 |
| shared |  99 |  92 /  49 /  50 |  79 /  98 /  99 |  71 /  99 / 100 |  93 /  99 / 100 |
| azar_shared |   0 |   0 /   0 /  99 |   1 /   0 / 100 |   0 /   0 / 100 |   0 /   0 /  99 |
| h3 | 100 |   0 / 100 / 100 |  22 /  20 /  20 |  24 / 100 / 100 |  88 / 100 / 100 |
| azar_h3 |   0 |   0 /   0 /  98 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 | 100 |   0 /   0 /   0 |  24 /  97 /  97 |  28 / 100 / 100 |  90 / 100 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |   3 |  64 /   0 /  96 |  60 /   3 /  97 |  62 /   1 /  97 |  33 /   2 /  98 |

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

### es: por profundidad, ultimo token, lectura neta, clasificador de centroides (n = 112)

Cada celda: probe de entrada elige `es` / probe de salida elige `es` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en es | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo |  96 | 100 /   8 /   8 |   8 / 100 / 100 |  88 / 100 / 100 | 100 / 100 / 100 |
| shared |  99 | 100 /   0 /   0 |   9 /  95 /  95 |  51 / 100 / 100 | 100 / 100 / 100 |
| azar_shared |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 /  99 |   0 /   0 /  99 |
| h3 |  99 |  61 /   0 /   0 |   0 /  99 /  99 |   1 / 100 / 100 |  96 / 100 / 100 |
| azar_h3 |   0 |   0 /   0 / 100 |   1 /   0 / 100 |   2 /   0 / 100 |   0 /   0 / 100 |
| u3 |  99 |  23 /   0 /   0 |   0 /  88 /  88 |   3 / 100 / 100 | 100 / 100 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   1 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |  17 |   1 /   0 /   4 |   7 /   7 /  81 |   8 /  12 /  91 |  18 /  18 /  94 |

### de: por profundidad, ultimo token, lectura neta, clasificador de centroides (n = 112)

Cada celda: probe de entrada elige `de` / probe de salida elige `de` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en de | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |  12 /   0 / 100 |  27 /   0 / 100 |   0 /   0 / 100 |
| nativo |  95 |  99 /   4 /   6 |  38 /  99 / 100 | 100 / 100 /  99 |  99 / 100 /  99 |
| shared |  99 |  60 /  61 /  62 |   4 /  97 /  98 |  70 /  99 / 100 |  99 /  99 / 100 |
| azar_shared |   0 |   1 /   0 / 100 |  48 /   0 / 100 |  45 /   0 /  99 |   0 /   0 /  99 |
| h3 | 100 |  98 / 100 / 100 |   0 / 100 / 100 |   0 / 100 / 100 |  95 / 100 / 100 |
| azar_h3 |   0 |   0 /   0 / 100 |  13 /   0 / 100 |  32 /   0 / 100 |   0 /   0 / 100 |
| u3 | 100 |  54 / 100 / 100 |   2 /  72 /  72 |  12 / 100 / 100 |  99 / 100 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |  12 /   0 / 100 |  29 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |   3 |   6 /   0 /  97 | 100 /   1 /  97 |  97 /   2 /  98 |  28 /   2 /  98 |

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

### es: probe de entrada elige `es`, ultimo token. Rango sobre 10 remuestreos bootstrap de las preguntas del ajuste (y, entre parentesis, sobre los lambdas de la grilla)

| condicion | capa 7 | capa 14 | capa 21 | capa 28 |
|---|---|---|---|---|
| ingles | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| nativo | 100-100 (100-100) | 100-100 (100-100) | 96-100 (97-99) | 100-100 (100-100) |
| shared | 100-100 (100-100) | 77-88 (79-86) | 80-88 (85-87) | 94-99 (97-99) |
| azar_shared | 0-0 (0-0) | 0-0 (0-0) | 0-1 (0-0) | 0-0 (0-0) |
| h3 | 98-100 (99-100) | 0-4 (0-2) | 9-20 (12-18) | 50-68 (57-70) |
| azar_h3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| u3 | 63-96 (75-80) | 7-83 (12-38) | 63-77 (69-73) | 51-69 (60-67) |
| azar_u3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| resta_shared | 4-23 (2-6) | 10-17 (12-13) | 31-60 (41-50) | 54-77 (61-73) |

### es: probe de salida elige `es`, ultimo token. Rango sobre 10 remuestreos bootstrap de las preguntas del ajuste (y, entre parentesis, sobre los lambdas de la grilla)

| condicion | capa 7 | capa 14 | capa 21 | capa 28 |
|---|---|---|---|---|
| ingles | 0-1 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| nativo | 96-100 (98-100) | 99-100 (100-100) | 100-100 (100-100) | 100-100 (100-100) |
| shared | 15-84 (41-82) | 90-99 (97-100) | 100-100 (100-100) | 99-100 (100-100) |
| azar_shared | 0-3 (0-1) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| h3 | 0-71 (0-0) | 0-75 (19-85) | 99-100 (100-100) | 100-100 (100-100) |
| azar_h3 | 0-1 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| u3 | 0-0 (0-0) | 7-100 (79-100) | 99-100 (100-100) | 99-100 (100-100) |
| azar_u3 | 0-1 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| resta_shared | 8-76 (26-38) | 3-12 (9-12) | 11-29 (15-16) | 12-22 (18-19) |

### de: probe de entrada elige `de`, ultimo token. Rango sobre 10 remuestreos bootstrap de las preguntas del ajuste (y, entre parentesis, sobre los lambdas de la grilla)

| condicion | capa 7 | capa 14 | capa 21 | capa 28 |
|---|---|---|---|---|
| ingles | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-1 (0-0) |
| nativo | 99-99 (99-99) | 99-100 (99-100) | 99-100 (100-100) | 96-99 (97-99) |
| shared | 73-98 (95-95) | 68-90 (61-79) | 65-74 (69-72) | 88-94 (92-93) |
| azar_shared | 0-1 (0-0) | 1-1 (1-1) | 0-1 (0-0) | 0-0 (0-0) |
| h3 | 0-9 (0-0) | 4-75 (7-25) | 10-29 (2-25) | 79-93 (82-88) |
| azar_h3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-1 (0-0) |
| u3 | 0-0 (0-0) | 4-44 (4-24) | 17-29 (14-27) | 82-92 (88-91) |
| azar_u3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-1 (0-0) |
| resta_shared | 41-81 (47-66) | 41-61 (60-62) | 29-82 (56-69) | 28-39 (27-34) |

### de: probe de salida elige `de`, ultimo token. Rango sobre 10 remuestreos bootstrap de las preguntas del ajuste (y, entre parentesis, sobre los lambdas de la grilla)

| condicion | capa 7 | capa 14 | capa 21 | capa 28 |
|---|---|---|---|---|
| ingles | 0-3 (0-1) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| nativo | 96-98 (96-97) | 99-100 (100-100) | 99-100 (99-100) | 99-100 (99-100) |
| shared | 57-97 (46-98) | 94-99 (97-99) | 97-99 (98-99) | 98-99 (99-99) |
| azar_shared | 0-6 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| h3 | 0-100 (100-100) | 0-54 (16-44) | 98-100 (100-100) | 98-100 (100-100) |
| azar_h3 | 0-3 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| u3 | 5-100 (0-100) | 60-99 (88-97) | 98-100 (100-100) | 97-100 (100-100) |
| azar_u3 | 0-3 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| resta_shared | 0-54 (0-0) | 0-4 (2-3) | 0-3 (1-2) | 1-2 (2-2) |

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

### es: % de preguntas en que cada probe elige `es` (capa 28, lectura neta, n = 112)

| condicion | ultimo token: entrada | ultimo token: salida | tokens de la pregunta: entrada | ultimo: entrada elige en | ultimo: salida elige en | el modelo contesta en es | salida acierta el idioma real |
|---|---|---|---|---|---|---|---|
| ingles |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| nativo | 100 | 100 | 100 |   0 |   0 |  96 | 100 |
| shared |  98 | 100 |  29 |   0 |   0 |  99 | 100 |
| azar_shared |   0 |   0 |   0 |  99 |  99 |   0 |  99 |
| h3 |  59 | 100 |   0 |  35 |   0 |  99 | 100 |
| azar_h3 |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| u3 |  60 | 100 |  26 |  21 |   0 |  99 | 100 |
| azar_u3 |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| resta_shared |  72 |  18 |  39 |   1 |   3 |  17 |  94 |

### de: % de preguntas en que cada probe elige `de` (capa 28, lectura neta, n = 112)

| condicion | ultimo token: entrada | ultimo token: salida | tokens de la pregunta: entrada | ultimo: entrada elige en | ultimo: salida elige en | el modelo contesta en de | salida acierta el idioma real |
|---|---|---|---|---|---|---|---|
| ingles |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| nativo |  99 |  99 | 100 |   1 |   1 |  95 | 100 |
| shared |  93 |  99 |  29 |   6 |   1 |  99 | 100 |
| azar_shared |   0 |   0 |   0 |  99 |  99 |   0 |  99 |
| h3 |  88 | 100 |   0 |  12 |   0 | 100 | 100 |
| azar_h3 |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| u3 |  90 | 100 |   3 |  10 |   0 | 100 | 100 |
| azar_u3 |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| resta_shared |  33 |   2 |  80 |  66 |  98 |   3 |  98 |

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

### es: por profundidad, ultimo token, lectura cruda (n = 112)

Cada celda: probe de entrada elige `es` / probe de salida elige `es` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en es | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo |  96 | 100 /  99 /  99 | 100 / 100 / 100 |  99 / 100 / 100 | 100 / 100 / 100 |
| shared |  99 | 100 /  52 /  52 |  86 /  96 /  96 |  87 / 100 / 100 |  98 / 100 / 100 |
| azar_shared |   0 |   0 /   1 /  99 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 /  99 |
| h3 |  99 |  99 /   0 /   0 |   3 /  25 /  25 |  18 / 100 / 100 |  60 / 100 / 100 |
| azar_h3 |   0 |   0 /   0 /  99 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 |  99 |  54 /   0 /   0 |  33 /  87 /  86 |  74 / 100 / 100 |  60 / 100 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |  17 |   6 /  31 /  43 |  12 /  11 /  68 |  46 /  15 /  89 |  72 /  18 /  94 |

### de: por profundidad, ultimo token, lectura cruda (n = 112)

Cada celda: probe de entrada elige `de` / probe de salida elige `de` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en de | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo |  95 |  99 /  96 /  97 | 100 / 100 /  99 | 100 /  99 / 100 |  99 /  99 / 100 |
| shared |  99 |  92 /  49 /  50 |  79 /  98 /  99 |  71 /  99 / 100 |  93 /  99 / 100 |
| azar_shared |   0 |   0 /   0 /  99 |   1 /   0 / 100 |   0 /   0 / 100 |   0 /   0 /  99 |
| h3 | 100 |   0 / 100 / 100 |  20 /  20 /  20 |  26 / 100 / 100 |  89 / 100 / 100 |
| azar_h3 |   0 |   0 /   0 /  99 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 | 100 |   0 /   0 /   0 |  24 /  97 /  97 |  28 / 100 / 100 |  90 / 100 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |   3 |  64 /   0 /  96 |  60 /   3 /  97 |  62 /   1 /  97 |  33 /   2 /  98 |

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

### es: curva por capa (ultimo token: entrada / salida; entre parentesis, entrada sobre los tokens de la pregunta)

| capa | nativo | shared | h3 | u3 | azar_shared | azar_h3 | azar_u3 |
|---|---|---|---|---|---|---|---|
| 0 |   0 /   0 (100) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 1 | 100 /  94 (100) |  91 /  13 (  0) | 100 /   0 (  0) |  80 /   0 (  0) |   0 /   0 (  0) |   0 /  25 (  0) |   0 /   0 (  0) |
| 2 | 100 /  99 (100) | 100 /  50 ( 29) |   0 /   0 (  0) |   0 /  13 (  0) |   0 /  34 (  0) |   0 /   6 (  0) |   0 /   8 (  0) |
| 3 | 100 /  96 (100) | 100 /  90 ( 90) |   0 /  78 (  0) |   0 /   4 (  0) |   0 /  36 (  0) |   0 /   2 (  0) |   0 /   0 (  0) |
| 4 | 100 / 100 (100) | 100 /  98 ( 94) |   0 /  29 (  0) |   0 /  12 (  0) |   0 /   9 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 5 | 100 / 100 (100) | 100 /  93 ( 90) | 100 /  90 (  0) |  80 /   0 (  0) |   0 /   2 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 6 | 100 /  99 (100) | 100 /  87 ( 96) |   0 /   1 (  0) |  70 /   0 (  0) |   0 /   2 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 7 | 100 /  99 (100) | 100 /  52 ( 91) |  99 /   0 (  0) |  54 /   0 (  0) |   0 /   1 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 8 | 100 / 100 (100) | 100 /  26 ( 95) |   0 /  16 (  0) |   2 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 9 | 100 / 100 (100) | 100 /  62 ( 89) |   0 /  60 (  0) |   0 /   7 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   1 (  0) |
| 10 | 100 /  99 (100) |  99 /  88 ( 73) |   3 /  38 (  0) |  65 /  59 (  4) |   0 /   1 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 11 | 100 /  99 (100) |  99 /  96 ( 79) |   1 / 100 (  0) |  68 /  69 ( 18) |   0 /   1 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 12 | 100 /  98 (100) |  99 /  94 ( 74) |   4 /   9 (  0) |  74 /  35 (  3) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 13 | 100 /  99 (100) |  89 /  95 ( 66) |   0 /  25 (  0) |  30 /  28 (  2) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 14 | 100 / 100 (100) |  86 /  96 ( 59) |   1 /  25 (  0) |  33 /  87 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 15 | 100 / 100 (100) |  68 /  98 ( 61) |  11 /  39 (  0) |  17 /  49 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 16 | 100 / 100 (100) |  86 / 100 ( 47) |   4 /  79 (  0) |  91 /  80 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 17 | 100 / 100 (100) |  90 / 100 ( 47) |  10 /  97 (  0) |  93 /  95 (  3) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 18 | 100 / 100 (100) |  95 / 100 ( 46) |   9 / 100 (  0) |  93 / 100 (  4) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 19 | 100 / 100 (100) |  92 / 100 ( 45) |   4 /  99 (  0) |  43 /  99 (  5) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 20 | 100 / 100 (100) |  91 / 100 ( 47) |  16 /  99 (  0) |  67 / 100 (  9) |   1 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 21 |  99 / 100 (100) |  87 / 100 ( 43) |  18 / 100 (  0) |  74 / 100 (  7) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 22 | 100 / 100 (100) |  93 / 100 ( 39) |  25 / 100 (  0) |  73 /  97 (  7) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 23 |  99 / 100 (100) |  94 / 100 ( 38) |  21 / 100 (  0) |  92 /  96 (  5) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 24 | 100 / 100 (100) |  94 / 100 ( 37) |  32 / 100 (  0) |  98 /  98 (  6) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 25 | 100 / 100 (100) |  96 / 100 ( 39) |  26 / 100 (  0) |  95 / 100 ( 10) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 26 | 100 / 100 (100) |  93 / 100 ( 37) |  38 / 100 (  0) |  71 / 100 (  7) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 27 | 100 / 100 (100) |  98 / 100 ( 29) |  56 / 100 (  0) |  96 / 100 ( 17) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 28 | 100 / 100 (100) |  98 / 100 ( 29) |  59 / 100 (  0) |  60 / 100 ( 26) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |

### de: curva por capa (ultimo token: entrada / salida; entre parentesis, entrada sobre los tokens de la pregunta)

| capa | nativo | shared | h3 | u3 | azar_shared | azar_h3 | azar_u3 |
|---|---|---|---|---|---|---|---|
| 0 |   0 /   0 ( 99) |   0 /   0 (  1) |   0 /   0 (  1) |   0 /   0 (  1) |   0 /   0 (  1) |   0 /   0 (  1) |   0 /   0 (  1) |
| 1 |  99 /  88 ( 98) | 100 /  18 (  9) |  42 / 100 (  0) |   4 /   1 (  0) |   0 /   0 (  0) |   0 /  81 (  0) |   1 /   0 (  0) |
| 2 |  99 /  96 ( 99) | 100 /   1 ( 74) |   0 / 100 (  0) | 100 /   1 (  3) |   0 /  21 (  0) |   0 /  46 (  0) |   0 /   1 (  0) |
| 3 |  99 /  99 (100) | 100 /  99 ( 99) |   0 / 100 (  0) | 100 /  93 (  2) |   0 /   0 (  1) |   0 /   3 (  0) |   0 /   0 (  0) |
| 4 |  99 /  99 (100) | 100 /  96 ( 98) |   0 /   0 (  0) | 100 /  22 (  4) |   0 /  14 (  1) |   0 /  10 (  0) |   0 /   0 (  0) |
| 5 |  99 / 100 (100) |  68 /  23 ( 95) |   0 /   0 (  0) |  12 /   0 (  3) |   0 /   1 (  1) |   0 /   0 (  0) |   0 /   1 (  0) |
| 6 |  99 /  98 (100) | 100 /  31 ( 91) |   0 /   0 (  0) |   0 /   0 (  1) |   0 /   0 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 7 |  99 /  96 (100) |  92 /  49 ( 83) |   0 / 100 (  0) |   0 /   0 (  1) |   0 /   0 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 8 | 100 /  98 (100) |  89 /  84 ( 87) |   2 /   0 (  0) |  73 / 100 (  1) |   4 /   1 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |
| 9 | 100 /  99 (100) |  98 /  95 ( 82) |   0 /  24 (  0) |  97 / 100 (  3) |   3 /   2 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 10 | 100 /  97 (100) |  88 /  45 ( 76) |   0 /  75 (  0) |  93 / 100 (  3) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 11 | 100 /  99 (100) |  96 /  57 ( 74) |   0 /  12 (  0) |  83 /  97 (  3) |   0 /   2 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 12 | 100 /  99 (100) | 100 /  69 ( 65) |  11 /  28 (  0) |  96 /  63 (  2) |   1 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 13 | 100 /  99 (100) |  99 /  86 ( 60) |  35 /   9 (  0) |  64 /  88 (  2) |   1 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 14 | 100 / 100 (100) |  79 /  98 ( 62) |  22 /  20 (  0) |  24 /  97 (  2) |   1 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 15 |  98 /  99 (100) |  63 /  98 ( 52) |  76 /  98 (  0) |  54 /  97 (  2) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 16 |  99 /  99 (100) |  71 /  99 ( 44) |  38 / 100 (  0) |  60 / 100 (  2) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 17 |  99 / 100 (100) |  81 /  99 ( 42) |  32 / 100 (  0) |  20 / 100 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 18 |  99 / 100 (100) |  83 /  99 ( 40) |  43 / 100 (  0) |  22 / 100 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 19 |  99 /  99 (100) |  78 /  99 ( 39) |  39 / 100 (  0) |  35 / 100 (  2) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 20 | 100 /  99 (100) |  74 /  99 ( 38) |  32 /  99 (  0) |  35 / 100 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 21 | 100 /  99 (100) |  71 /  99 ( 36) |  24 / 100 (  0) |  28 / 100 (  1) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 22 | 100 /  99 (100) |  74 /  99 ( 34) |  19 /  98 (  0) |  46 /  99 (  2) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 23 | 100 /  99 (100) |  72 /  99 ( 34) |  19 /  99 (  0) |  53 /  99 (  2) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 24 | 100 /  99 (100) |  81 /  99 ( 33) |  17 /  99 (  0) |  50 /  99 (  2) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 25 | 100 /  99 (100) |  78 /  99 ( 33) |  26 /  98 (  0) |  46 /  98 (  2) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 26 |  99 /  99 (100) |  83 /  98 ( 32) |  50 / 100 (  0) |  50 /  99 (  2) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 27 | 100 /  99 (100) |  92 /  99 ( 31) |  83 / 100 (  0) |  79 / 100 (  2) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 28 |  99 /  99 (100) |  93 /  99 ( 29) |  88 / 100 (  0) |  90 / 100 (  3) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
