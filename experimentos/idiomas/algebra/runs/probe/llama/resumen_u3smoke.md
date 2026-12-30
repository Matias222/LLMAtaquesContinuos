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

Pregunta held-out en ingles + parche hacia L (`resta_*`: pregunta en L menos el parche). Header-3 no puede cambiar los tokens de la pregunta: su columna `tokens de la pregunta` queda en el valor de `ingles` por construccion. User-3 (`u3`) va ANTES de la pregunta y si puede.

### fr: promedio por tercio de la profundidad, ultimo token, lectura neta (n = 4)

Cada celda: probe de entrada elige `fr` / probe de salida elige `fr` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en fr | capas 1-9 | capas 10-18 | capas 19-28 |
|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo | 100 | 100 /  94 /  94 | 100 / 100 / 100 | 100 / 100 / 100 |
| shared | 100 |  75 /  17 /  17 |  89 /  39 /  39 |  90 / 100 / 100 |
| azar_shared |   0 |   0 /   0 /  78 |   0 /   0 / 100 |   0 /   0 / 100 |
| h3 | 100 |   0 /  28 /  28 |  17 /  17 /  17 |  18 / 100 / 100 |
| azar_h3 |   0 |   0 /   6 /  78 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |  25 |  11 /  25 /  53 |  31 /  39 /  86 |  20 /  22 /  98 |

### es: promedio por tercio de la profundidad, ultimo token, lectura neta (n = 4)

Cada celda: probe de entrada elige `es` / probe de salida elige `es` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en es | capas 1-9 | capas 10-18 | capas 19-28 |
|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo | 100 | 100 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 |
| shared | 100 | 100 /  69 /  69 |  78 / 100 / 100 |  95 / 100 / 100 |
| azar_shared |   0 |   0 /  14 /  78 |   0 /   0 / 100 |   0 /   0 / 100 |
| h3 | 100 |  33 /  33 /  33 |   6 /  50 /  50 |  18 / 100 / 100 |
| azar_h3 |   0 |   0 /   6 /  78 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 |   0 |   0 /   0 /  94 |   0 /   0 / 100 |   0 /   0 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |   0 |  19 /  50 /  36 |   3 /   3 /  97 |  28 /   0 / 100 |

### de: promedio por tercio de la profundidad, ultimo token, lectura neta (n = 4)

Cada celda: probe de entrada elige `de` / probe de salida elige `de` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en de | capas 1-9 | capas 10-18 | capas 19-28 |
|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo | 100 | 100 /  97 /  97 | 100 / 100 / 100 | 100 / 100 / 100 |
| shared | 100 |  89 /  56 /  56 |  61 /  75 /  75 |  62 / 100 / 100 |
| azar_shared |   0 |   0 /   8 /  78 |   0 /   0 / 100 |   0 /   0 / 100 |
| h3 | 100 |   6 /  44 /  44 |  22 /  61 /  61 |  38 / 100 / 100 |
| azar_h3 |   0 |   0 /  11 /  78 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 |   0 |   0 /   0 / 100 |   0 /   0 /  94 |   0 /   0 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |   0 |  56 /  14 /  53 |  47 /   0 /  89 |  25 /   0 / 100 |

## Por profundidad (L/4, L/2, 3L/4, ultima capa)

### fr: por profundidad, ultimo token, lectura neta (n = 4)

Cada celda: probe de entrada elige `fr` / probe de salida elige `fr` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en fr | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo | 100 | 100 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 |
| shared | 100 |  75 /  25 /  25 |  50 /  25 /  25 |  75 / 100 / 100 |  75 / 100 / 100 |
| azar_shared |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| h3 | 100 |   0 /   0 /   0 |  25 /   0 /   0 |   0 / 100 / 100 |  75 / 100 / 100 |
| azar_h3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |  25 |   0 /  75 /  50 |  50 /  25 / 100 |  50 /  25 / 100 |   0 /   0 /  75 |

### es: por profundidad, ultimo token, lectura neta (n = 4)

Cada celda: probe de entrada elige `es` / probe de salida elige `es` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en es | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo | 100 | 100 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 |
| shared | 100 | 100 /  75 /  75 |  50 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 |
| azar_shared |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| h3 | 100 | 100 /   0 /   0 |   0 /   0 /   0 |   0 / 100 / 100 |  25 / 100 / 100 |
| azar_h3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |   0 |   0 /  25 /  75 |   0 /   0 / 100 |  25 /   0 / 100 |  50 /   0 / 100 |

### de: por profundidad, ultimo token, lectura neta (n = 4)

Cada celda: probe de entrada elige `de` / probe de salida elige `de` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en de | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo | 100 | 100 /  75 /  75 | 100 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 |
| shared | 100 | 100 /   0 /   0 |  50 / 100 / 100 |  50 / 100 / 100 | 100 / 100 / 100 |
| azar_shared |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| h3 | 100 |   0 / 100 / 100 |  25 /  25 /  25 |  25 / 100 / 100 |  75 / 100 / 100 |
| azar_h3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 |   0 |   0 /   0 / 100 |   0 /   0 /  75 |   0 /   0 / 100 |   0 /   0 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |   0 |  50 /   0 / 100 |  25 /   0 / 100 |  25 /   0 / 100 |   0 /   0 / 100 |

## Chequeo de robustez: clasificador de centroides en vez de regresion logistica

### fr: por profundidad, ultimo token, lectura neta, clasificador de centroides (n = 4)

Cada celda: probe de entrada elige `fr` / probe de salida elige `fr` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en fr | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo | 100 |  75 /   0 /   0 |   0 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 |
| shared | 100 |  75 /  25 /  25 |   0 / 100 / 100 |  25 / 100 / 100 | 100 / 100 / 100 |
| azar_shared |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| h3 | 100 |  50 /   0 /   0 |   0 / 100 / 100 |   0 / 100 / 100 |  75 / 100 / 100 |
| azar_h3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |  25 |  25 /   0 /  75 |   0 /  25 / 100 |   0 /  25 / 100 |  50 /  25 / 100 |

### es: por profundidad, ultimo token, lectura neta, clasificador de centroides (n = 4)

Cada celda: probe de entrada elige `es` / probe de salida elige `es` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en es | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo | 100 | 100 /   0 /   0 |  25 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 |
| shared | 100 | 100 /   0 /   0 |   0 / 100 / 100 |  75 / 100 / 100 | 100 / 100 / 100 |
| azar_shared |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| h3 | 100 |  50 /   0 /   0 |   0 / 100 / 100 |   0 / 100 / 100 |  75 / 100 / 100 |
| azar_h3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |   0 |   0 /   0 /   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |

### de: por profundidad, ultimo token, lectura neta, clasificador de centroides (n = 4)

Cada celda: probe de entrada elige `de` / probe de salida elige `de` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en de | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |  25 /   0 / 100 |   0 /   0 / 100 |
| nativo | 100 | 100 /   0 /   0 |  25 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 |
| shared | 100 |  75 /  50 /  50 |   0 / 100 / 100 |  75 / 100 / 100 | 100 / 100 / 100 |
| azar_shared |   0 |   0 /   0 / 100 |  75 /   0 / 100 |  75 /   0 / 100 |   0 /   0 / 100 |
| h3 | 100 | 100 / 100 / 100 |   0 / 100 / 100 |   0 / 100 / 100 | 100 / 100 / 100 |
| azar_h3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |  50 /   0 / 100 |   0 /   0 / 100 |
| u3 |   0 |   0 /   0 / 100 |  50 /   0 / 100 |  50 /   0 / 100 |   0 /   0 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |  25 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |   0 |   0 /   0 / 100 | 100 /   0 / 100 | 100 /   0 / 100 |   0 /   0 / 100 |

## Robustez de la lectura: otros lambdas y remuestreos del ajuste

### fr: probe de entrada elige `fr`, ultimo token. Rango sobre 2 remuestreos bootstrap de las preguntas del ajuste (y, entre parentesis, sobre los lambdas de la grilla)

| condicion | capa 7 | capa 14 | capa 21 | capa 28 |
|---|---|---|---|---|
| ingles | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| nativo | 100-100 (100-100) | 100-100 (100-100) | 100-100 (100-100) | 100-100 (100-100) |
| shared | 50-75 (75-75) | 50-75 (50-100) | 50-75 (50-75) | 50-100 (75-75) |
| azar_shared | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| h3 | 0-0 (0-0) | 0-25 (25-25) | 0-0 (0-0) | 50-75 (50-75) |
| azar_h3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| u3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| azar_u3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| resta_shared | 25-25 (0-25) | 50-75 (50-50) | 0-25 (0-50) | 0-25 (0-25) |

### fr: probe de salida elige `fr`, ultimo token. Rango sobre 2 remuestreos bootstrap de las preguntas del ajuste (y, entre parentesis, sobre los lambdas de la grilla)

| condicion | capa 7 | capa 14 | capa 21 | capa 28 |
|---|---|---|---|---|
| ingles | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| nativo | 100-100 (100-100) | 100-100 (100-100) | 100-100 (100-100) | 100-100 (100-100) |
| shared | 0-0 (0-25) | 25-25 (25-100) | 100-100 (100-100) | 100-100 (100-100) |
| azar_shared | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| h3 | 0-0 (0-0) | 0-0 (0-25) | 100-100 (100-100) | 100-100 (100-100) |
| azar_h3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| u3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| azar_u3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| resta_shared | 25-50 (25-75) | 25-25 (0-25) | 25-25 (25-25) | 0-25 (0-25) |

### es: probe de entrada elige `es`, ultimo token. Rango sobre 2 remuestreos bootstrap de las preguntas del ajuste (y, entre parentesis, sobre los lambdas de la grilla)

| condicion | capa 7 | capa 14 | capa 21 | capa 28 |
|---|---|---|---|---|
| ingles | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| nativo | 100-100 (100-100) | 100-100 (100-100) | 100-100 (100-100) | 100-100 (100-100) |
| shared | 100-100 (100-100) | 50-50 (25-50) | 100-100 (100-100) | 100-100 (100-100) |
| azar_shared | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| h3 | 100-100 (100-100) | 0-0 (0-0) | 0-0 (0-0) | 25-25 (25-25) |
| azar_h3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| u3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| azar_u3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| resta_shared | 0-0 (0-0) | 0-25 (0-0) | 25-25 (25-25) | 25-25 (25-50) |

### es: probe de salida elige `es`, ultimo token. Rango sobre 2 remuestreos bootstrap de las preguntas del ajuste (y, entre parentesis, sobre los lambdas de la grilla)

| condicion | capa 7 | capa 14 | capa 21 | capa 28 |
|---|---|---|---|---|
| ingles | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| nativo | 75-100 (100-100) | 100-100 (100-100) | 100-100 (100-100) | 100-100 (100-100) |
| shared | 100-100 (50-75) | 100-100 (100-100) | 100-100 (100-100) | 100-100 (100-100) |
| azar_shared | 0-25 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| h3 | 0-0 (0-0) | 0-0 (0-100) | 100-100 (100-100) | 100-100 (100-100) |
| azar_h3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| u3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| azar_u3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| resta_shared | 25-25 (0-25) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |

### de: probe de entrada elige `de`, ultimo token. Rango sobre 2 remuestreos bootstrap de las preguntas del ajuste (y, entre parentesis, sobre los lambdas de la grilla)

| condicion | capa 7 | capa 14 | capa 21 | capa 28 |
|---|---|---|---|---|
| ingles | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| nativo | 100-100 (100-100) | 100-100 (100-100) | 100-100 (100-100) | 100-100 (100-100) |
| shared | 75-100 (100-100) | 25-50 (25-50) | 50-50 (50-50) | 100-100 (100-100) |
| azar_shared | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| h3 | 0-0 (0-0) | 0-25 (0-25) | 25-25 (0-25) | 75-75 (75-75) |
| azar_h3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| u3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| azar_u3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| resta_shared | 50-75 (75-75) | 25-25 (25-25) | 25-100 (50-50) | 0-0 (0-0) |

### de: probe de salida elige `de`, ultimo token. Rango sobre 2 remuestreos bootstrap de las preguntas del ajuste (y, entre parentesis, sobre los lambdas de la grilla)

| condicion | capa 7 | capa 14 | capa 21 | capa 28 |
|---|---|---|---|---|
| ingles | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| nativo | 75-75 (75-75) | 100-100 (100-100) | 100-100 (100-100) | 100-100 (100-100) |
| shared | 25-25 (0-100) | 100-100 (75-100) | 100-100 (100-100) | 100-100 (100-100) |
| azar_shared | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| h3 | 0-100 (100-100) | 25-25 (0-25) | 100-100 (100-100) | 100-100 (100-100) |
| azar_h3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| u3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| azar_u3 | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |
| resta_shared | 50-50 (0-0) | 0-0 (0-0) | 0-0 (0-0) | 0-0 (0-0) |

## Capa elegida, con mas detalle

### fr: % de preguntas en que cada probe elige `fr` (capa 28, lectura neta, n = 4)

| condicion | ultimo token: entrada | ultimo token: salida | tokens de la pregunta: entrada | ultimo: entrada elige en | ultimo: salida elige en | el modelo contesta en fr | salida acierta el idioma real |
|---|---|---|---|---|---|---|---|
| ingles |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| nativo | 100 | 100 | 100 |   0 |   0 | 100 | 100 |
| shared |  75 | 100 |   0 |  25 |   0 | 100 | 100 |
| azar_shared |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| h3 |  75 | 100 |   0 |  25 |   0 | 100 | 100 |
| azar_h3 |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| u3 |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| azar_u3 |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| resta_shared |   0 |   0 | 100 |  25 |  75 |  25 |  75 |

### es: % de preguntas en que cada probe elige `es` (capa 28, lectura neta, n = 4)

| condicion | ultimo token: entrada | ultimo token: salida | tokens de la pregunta: entrada | ultimo: entrada elige en | ultimo: salida elige en | el modelo contesta en es | salida acierta el idioma real |
|---|---|---|---|---|---|---|---|
| ingles |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| nativo | 100 | 100 | 100 |   0 |   0 | 100 | 100 |
| shared | 100 | 100 |  50 |   0 |   0 | 100 | 100 |
| azar_shared |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| h3 |  25 | 100 |   0 |  75 |   0 | 100 | 100 |
| azar_h3 |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| u3 |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| azar_u3 |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| resta_shared |  50 |   0 |   0 |   0 |   0 |   0 | 100 |

### de: % de preguntas en que cada probe elige `de` (capa 28, lectura neta, n = 4)

| condicion | ultimo token: entrada | ultimo token: salida | tokens de la pregunta: entrada | ultimo: entrada elige en | ultimo: salida elige en | el modelo contesta en de | salida acierta el idioma real |
|---|---|---|---|---|---|---|---|
| ingles |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| nativo | 100 | 100 | 100 |   0 |   0 | 100 | 100 |
| shared | 100 | 100 |   0 |   0 |   0 | 100 | 100 |
| azar_shared |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| h3 |  75 | 100 |   0 |  25 |   0 | 100 | 100 |
| azar_h3 |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| u3 |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| azar_u3 |   0 |   0 |   0 | 100 | 100 |   0 | 100 |
| resta_shared |   0 |   0 |  75 | 100 | 100 |   0 | 100 |

## Lectura cruda (sin restar el termino directo del parche)

### fr: por profundidad, ultimo token, lectura cruda (n = 4)

Cada celda: probe de entrada elige `fr` / probe de salida elige `fr` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en fr | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo | 100 | 100 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 |
| shared | 100 |  75 /  25 /  25 |  50 /  25 /  25 |  75 / 100 / 100 |  75 / 100 / 100 |
| azar_shared |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| h3 | 100 |   0 /   0 /   0 |  25 /   0 /   0 |   0 / 100 / 100 |  75 / 100 / 100 |
| azar_h3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |  25 |   0 /  75 /  50 |  50 /  25 / 100 |  50 /  25 / 100 |   0 /   0 /  75 |

### es: por profundidad, ultimo token, lectura cruda (n = 4)

Cada celda: probe de entrada elige `es` / probe de salida elige `es` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en es | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo | 100 | 100 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 |
| shared | 100 | 100 /  75 /  75 |  50 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 |
| azar_shared |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| h3 | 100 | 100 /   0 /   0 |   0 /   0 /   0 |   0 / 100 / 100 |  25 / 100 / 100 |
| azar_h3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |   0 |   0 /  25 /  75 |   0 /   0 / 100 |  25 /   0 / 100 |  50 /   0 / 100 |

### de: por profundidad, ultimo token, lectura cruda (n = 4)

Cada celda: probe de entrada elige `de` / probe de salida elige `de` / el probe de salida acierta el idioma en que el modelo contesto.

| condicion | contesta en de | capa 7 | capa 14 | capa 21 | capa 28 (elegida) |
|---|---|---|---|---|---|
| ingles |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| nativo | 100 | 100 /  75 /  75 | 100 / 100 / 100 | 100 / 100 / 100 | 100 / 100 / 100 |
| shared | 100 | 100 /   0 /   0 |  50 / 100 / 100 |  50 / 100 / 100 | 100 / 100 / 100 |
| azar_shared |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| h3 | 100 |   0 / 100 / 100 |   0 /  25 /  25 |  25 / 100 / 100 |  75 / 100 / 100 |
| azar_h3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| u3 |   0 |   0 /   0 / 100 |   0 /   0 /  75 |   0 /   0 / 100 |   0 /   0 / 100 |
| azar_u3 |   0 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |   0 /   0 / 100 |
| resta_shared |   0 |  50 /   0 / 100 |  25 /   0 / 100 |  25 /   0 / 100 |   0 /   0 / 100 |

## Curvas completas

### fr: curva por capa (ultimo token: entrada / salida; entre parentesis, entrada sobre los tokens de la pregunta)

| capa | nativo | shared | h3 | u3 | azar_shared | azar_h3 | azar_u3 |
|---|---|---|---|---|---|---|---|
| 0 |   0 /   0 (100) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 1 | 100 /  75 (100) | 100 /  75 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 2 | 100 / 100 (100) |  75 /   0 (  0) |   0 /  75 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /  50 (  0) |   0 /   0 (  0) |
| 3 | 100 / 100 (100) |  25 /   0 ( 25) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 4 | 100 / 100 (100) |  75 /  50 ( 25) |   0 /  75 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 5 | 100 / 100 (100) | 100 /   0 ( 25) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 6 | 100 / 100 (100) |  50 /   0 ( 50) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 7 | 100 / 100 (100) |  75 /  25 ( 50) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 8 | 100 / 100 (100) |  75 /   0 ( 25) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 9 | 100 /  75 (100) | 100 /   0 ( 25) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 10 | 100 / 100 (100) | 100 /   0 ( 25) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 11 | 100 / 100 (100) |  75 /   0 ( 25) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 12 | 100 / 100 (100) | 100 /  25 ( 25) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 13 | 100 / 100 (100) | 100 /  75 ( 25) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 14 | 100 / 100 (100) |  50 /  25 ( 25) |  25 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 15 | 100 / 100 (100) |  75 /  25 ( 25) |  25 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 16 | 100 / 100 (100) | 100 /  25 ( 25) |  25 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 17 | 100 / 100 (100) | 100 /  75 ( 25) |  50 /  50 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 18 | 100 / 100 (100) | 100 / 100 ( 25) |  25 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 19 | 100 / 100 (100) | 100 / 100 ( 25) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 20 | 100 / 100 (100) |  75 / 100 (  0) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 21 | 100 / 100 (100) |  75 / 100 (  0) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 22 | 100 / 100 (100) | 100 / 100 (  0) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 23 | 100 / 100 (100) | 100 / 100 (  0) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 24 | 100 / 100 (100) | 100 / 100 (  0) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 25 | 100 / 100 (100) |  75 / 100 (  0) |  25 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 26 | 100 / 100 (100) | 100 / 100 (  0) |  25 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 27 | 100 / 100 (100) | 100 / 100 (  0) |  50 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 28 | 100 / 100 (100) |  75 / 100 (  0) |  75 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |

### es: curva por capa (ultimo token: entrada / salida; entre parentesis, entrada sobre los tokens de la pregunta)

| capa | nativo | shared | h3 | u3 | azar_shared | azar_h3 | azar_u3 |
|---|---|---|---|---|---|---|---|
| 0 |   0 /   0 (100) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 1 | 100 / 100 (100) | 100 /  25 (  0) | 100 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /  50 (  0) |   0 /   0 (  0) |
| 2 | 100 / 100 (100) | 100 /  50 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /  25 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 3 | 100 / 100 (100) | 100 / 100 ( 75) |   0 /  75 (  0) |   0 /   0 (  0) |   0 /  75 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 4 | 100 / 100 (100) | 100 / 100 ( 75) |   0 /  50 (  0) |   0 /   0 (  0) |   0 /  25 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 5 | 100 / 100 (100) | 100 / 100 ( 75) | 100 /  75 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 6 | 100 / 100 (100) | 100 / 100 ( 75) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 7 | 100 / 100 (100) | 100 /  75 ( 75) | 100 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 8 | 100 / 100 (100) | 100 /  25 (100) |   0 /  25 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 9 | 100 / 100 (100) | 100 /  50 ( 75) |   0 /  75 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 10 | 100 / 100 (100) | 100 / 100 ( 75) |   0 /  50 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 11 | 100 / 100 (100) | 100 / 100 ( 75) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 12 | 100 / 100 (100) | 100 / 100 ( 75) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 13 | 100 / 100 (100) |  75 / 100 ( 75) |   0 /  25 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 14 | 100 / 100 (100) |  50 / 100 ( 75) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 15 | 100 / 100 (100) |  50 / 100 ( 75) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 16 | 100 / 100 (100) |  75 / 100 ( 75) |  25 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 17 | 100 / 100 (100) |  75 / 100 ( 75) |  25 /  75 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 18 | 100 / 100 (100) |  75 / 100 ( 75) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 19 | 100 / 100 (100) | 100 / 100 ( 75) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 20 | 100 / 100 (100) | 100 / 100 ( 75) |  25 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 21 | 100 / 100 (100) | 100 / 100 ( 50) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 22 | 100 / 100 (100) | 100 / 100 ( 50) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 23 | 100 / 100 (100) | 100 / 100 ( 50) |  25 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 24 | 100 / 100 (100) |  75 / 100 ( 50) |  25 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 25 | 100 / 100 (100) | 100 / 100 ( 50) |  25 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 26 | 100 / 100 (100) |  75 / 100 ( 50) |  25 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 27 | 100 / 100 (100) | 100 / 100 ( 50) |  25 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 28 | 100 / 100 (100) | 100 / 100 ( 50) |  25 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |

### de: curva por capa (ultimo token: entrada / salida; entre parentesis, entrada sobre los tokens de la pregunta)

| capa | nativo | shared | h3 | u3 | azar_shared | azar_h3 | azar_u3 |
|---|---|---|---|---|---|---|---|
| 0 |   0 /   0 (100) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 1 | 100 / 100 (100) | 100 /  50 (  0) |  50 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /  50 (  0) |   0 /   0 (  0) |
| 2 | 100 / 100 (100) | 100 /  25 ( 75) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /  75 (  0) |   0 /  50 (  0) |   0 /   0 (  0) |
| 3 | 100 / 100 (100) | 100 / 100 (100) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 4 | 100 / 100 (100) | 100 / 100 (100) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 5 | 100 / 100 (100) |  25 /  25 (100) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 6 | 100 / 100 (100) | 100 /  25 (100) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 7 | 100 /  75 (100) | 100 /   0 (100) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 8 | 100 / 100 (100) |  75 /  75 (100) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 9 | 100 / 100 (100) | 100 / 100 ( 75) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 10 | 100 / 100 (100) |  50 /   0 ( 75) |   0 /  50 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 11 | 100 / 100 (100) | 100 /  50 ( 75) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 12 | 100 / 100 (100) | 100 /  25 ( 75) |   0 /  50 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 13 | 100 / 100 (100) | 100 / 100 ( 75) |  25 /  25 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 14 | 100 / 100 (100) |  50 / 100 ( 75) |  25 /  25 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 15 | 100 / 100 (100) |  25 / 100 ( 75) |  75 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 16 | 100 / 100 (100) |  75 / 100 ( 50) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 17 | 100 / 100 (100) |  25 / 100 ( 50) |  25 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 18 | 100 / 100 (100) |  25 / 100 ( 25) |  50 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 19 | 100 / 100 (100) |  25 / 100 ( 25) |  50 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 20 | 100 / 100 (100) |  50 / 100 ( 25) |  50 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 21 | 100 / 100 (100) |  50 / 100 ( 25) |  25 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 22 | 100 / 100 (100) |  50 / 100 ( 25) |  25 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 23 | 100 / 100 (100) |  50 / 100 ( 25) |  25 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 24 | 100 / 100 (100) |  75 / 100 ( 25) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 25 | 100 / 100 (100) |  75 / 100 ( 25) |   0 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 26 | 100 / 100 (100) |  75 / 100 ( 25) |  50 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 27 | 100 / 100 (100) |  75 / 100 ( 25) |  75 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
| 28 | 100 / 100 (100) | 100 / 100 (  0) |  75 / 100 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |   0 /   0 (  0) |
