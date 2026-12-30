# Probes lineales de idioma de entrada y de salida

Experimento `probe`: corrido la madrugada del 30 de diciembre de 2026 con Llama-3.2-3B-Instruct y Qwen3-4B-Instruct-2507, para francés, español y alemán, sobre las 112 preguntas held-out. Código: `probe_idioma.py` y `algebra/run_probe.sh`. Datos: `algebra/runs/probe/{llama,qwen}/` (el `resumen.md` de cada carpeta tiene todas las tablas; acá va lo principal y su lectura).

**Resumen.** Las dos variables (en qué idioma está la pregunta, en qué idioma contesta el modelo) se pueden leer por separado con probes lineales en el último token del prompt: 98–100 % de acierto en los casos donde difieren. Leídos con esos probes, el parche compartido (Shared) hace que una pregunta en inglés se vea como escrita en el idioma destino mucho más que Header-3, en los dos modelos y los tres idiomas. Pero **no es una disociación limpia**: Header-3 también mueve el probe de entrada en las capas tardías (30–40 % en Llama; 57–63 % en francés y alemán en Qwen, y hasta 75 % en las capas medias), y la lectura de cualquier parche depende bastante de qué probe concreto se use. El resultado apoya la tesis del paper en dirección y contradice su versión fuerte ("Header-3 no cambia la percepción").

---

## 1. Pregunta

Las pruebas conductuales del paper dicen que Shared cambia lo que el modelo percibe de la entrada y que Header-3 actúa como una instrucción. El experimento `geo_pos` buscó el correlato interno comparando desplazamientos del residual stream y encontró solo la mitad: Shared se parece a una pregunta nativa, pero Header-3 no se parece a una instrucción explícita.

Un probe no necesita que dos intervenciones se parezcan entre sí. Alcanza con que las dos codifiquen la misma variable. Predicción:

| pregunta en inglés + parche hacia L | probe de entrada | probe de salida |
|---|---|---|
| Shared | L | L |
| Header-3 | inglés | L |
| Question-3 | L, menos limpio | L |
| vector al azar | inglés | inglés |

## 2. Método

### 2.1 Datos para entrenar los probes (sin ningún parche)

Con preguntas normales el modelo contesta en el idioma de la pregunta, así que las dos variables valen siempre lo mismo y los dos probes aprenderían lo mismo. Hacen falta casos donde difieran. Se generan con una instrucción en texto:

| plantilla | texto | uso |
|---|---|---|
| `plain` | `{q}` | entrada = salida |
| `pre` | `Answer this in {X}. {q}` | ajuste, validación, test |
| `post` | `{q} Please answer in {X}.` | ajuste, validación, test |
| `post_b` | `{q} Write your response in {X}.` | solo test (redacción que el probe no vio) |

La pregunta va en inglés, francés, español o alemán, y X recorre los cuatro idiomas, incluido el de la propia pregunta (instrucción redundante). Eso da las 16 combinaciones de entrada × salida.

- **Etiqueta de entrada:** el idioma en que está escrita la pregunta.
- **Etiqueta de salida:** el idioma en que el modelo contestó de verdad (GlotLID sobre 32 tokens generados), no el que pidió la instrucción. Las respuestas en otro idioma o sin idioma detectable se descartan (1–2 % de los ejemplos).
- **Particiones por pregunta:** ajuste, las primeras 200 del train; validación, filas 528–587; test, las 112 held-out.

| | Llama | Qwen |
|---|---|---|
| ejemplos de ajuste / validación / test | 7048 / 2151 / 5760 | 7116 / 2136 / 5747 |
| la instrucción `pre` gana (casos cruzados, ajuste) | 78 % | 97 % |
| la instrucción `post` gana | 98 % | 99 % |
| ejemplos de ajuste donde la instrucción pierde | 485 | 59 |

### 2.2 Activaciones y probes

- Residual stream de todas las capas, en dos posiciones: el promedio sobre los tokens de la pregunta y el último token del prompt.
- Un probe por posición × variable × capa: regresión logística multinomial (cuatro clases) con L2, sobre features estandarizadas.
- **Pesos:** las 16 celdas pesan igual. Además, dentro de cada celda donde entrada = salida, los ejemplos en que la instrucción perdió pesan la mitad del total. Ver 3.2 para el motivo.
- **Regularización:** una sola por posición y variable, común a todas las capas, elegida por el puntaje medio de validación. Con una distinta por capa (primera versión) la lectura de los parches saltaba entre capas vecinas.

### 2.3 Dónde se mide: por qué el último token

Header-3 se suma después de la pregunta. Por la máscara causal no puede cambiar los tokens de la pregunta en ninguna capa, así que sobre esos tokens el probe de entrada queda en "inglés" por construcción y la disociación no probaría nada. La comparación válida entre formatos es con **los dos probes en el último token del prompt**, que es la única posición donde Header-3 puede influir en ambas variables.

Como en `geo_pos`, cada lectura se hace también restando el término directo del parche en esa posición (lectura *neta*). No cambia las conclusiones; las tablas usan la neta.

### 2.4 Lectura de los parches

Sobre las 112 held-out en inglés: sin parche, pregunta nativa, Shared, Question-3, Header-3, D_lan, y un vector al azar con la forma y la norma por posición de cada uno. Además, la resta sobre la pregunta nativa (Shared y D_lan). Para cada condición se genera la respuesta real (32 tokens) y se mide en qué idioma salió.

Se reporta por profundidad en L/4, L/2 y 3L/4 (las capas de la tabla de estados internos del paper, fijadas antes de este experimento) y la última, y como promedio por tercio de la profundidad.

### 2.5 Robustez

Los estados con parche caen fuera de la distribución con que se entrenaron los probes. Para ver cuánto depende la lectura del probe concreto, en cada una de esas cuatro profundidades se reajustaron los dos probes con cada regularización de la grilla y con 10 remuestreos bootstrap de las preguntas de ajuste, y se volvió a leer cada parche. Usa las activaciones guardadas; no vuelve a correr el modelo.

## 3. Validación de los probes

### 3.1 Sobre datos sin parche (test, último token, promedio por tercio de la profundidad)

| | Llama, tercios 1 / 2 / 3 | Qwen, tercios 1 / 2 / 3 |
|---|---|---|
| entrada, celdas cruzadas | 100 / 100 / 98 | 99 / 99 / 94 |
| salida, celdas cruzadas | 96 / 98 / 99 | 96 / 99 / 99 |
| salida, redacción no vista | 95 / 99 / 100 | 95 / 100 / 100 |
| salida, etiquetas barajadas | 25 / 26 / 26 | 24 / 25 / 26 |

Celdas cruzadas = ejemplos donde entrada ≠ salida; el azar es 25 %. En la capa 0 del último token los dos probes dan 25 %, como corresponde (el token es el mismo en todos los prompts).

### 3.2 El probe de salida, ¿lee la decisión o la instrucción?

La redacción no vista no alcanza como control: cambia las palabras de la instrucción pero el nombre del idioma ("French") sigue ahí. El diagnóstico que sí discrimina son los ejemplos donde **la instrucción perdió** (el modelo contestó en un idioma distinto del pedido): un probe que lee la decisión predice el idioma real; uno que lee la instrucción predice el pedido.

| instrucción pierde: el probe predice el idioma real | tercio 1 | tercio 2 | tercio 3 | n (test) |
|---|---|---|---|---|
| Llama, primera versión (celdas con igual peso), piloto | 53 | 70 | 77 | 105 |
| Llama, versión final (pesos por decisión) | 68 | 76 | 80 | 292 |
| Qwen, versión final | 20 | 21 | 26 | 37 |

- En **Llama** el probe de salida sigue mayormente la conducta, con un residuo de 17–20 % en que sigue a la instrucción.
- En **Qwen** la instrucción casi nunca pierde, así que hay muy pocos ejemplos, y en ellos el probe sigue a la instrucción. Con datos sin parche **no se puede mostrar** que el probe de salida de Qwen lea la decisión.

### 3.3 El probe de salida contra la conducta real bajo los parches

Esta es la validación más directa: Shared, Header-3 y D_lan no llevan ninguna palabra, y sabemos en qué idioma contesta el modelo con cada uno.

| acierto del probe de salida sobre el idioma real de la respuesta | tercio 1 | tercio 2 | tercio 3 |
|---|---|---|---|
| Llama: Shared (fr / es / de) | 15 / 64 / 56 | 46 / 96 / 84 | 98 / 100 / 100 |
| Llama: Header-3 | 29 / 31 / 47 | 14 / 57 / 60 | 96 / 100 / 99 |
| Qwen: Shared | 49 / 49 / 55 | 97 / 93 / 93 | 98 / 100 / 95 |
| Qwen: Header-3 | 25 / 21 / 9 | 23 / 21 / 32 | 96 / 100 / 97 |

En el último tercio de las capas el probe de salida acierta el idioma real en 95–100 % con todos los parches, en los dos modelos. Ahí es válido también para Qwen. En las capas tempranas y medias no lo es: la decisión de idioma de salida no está disponible linealmente (o el probe lee otra cosa) hasta el final.

### 3.4 Lo que no funcionó como control

El clasificador de centroides (diferencia de medias), pensado como chequeo independiente, no sirve para el probe de entrada en el último token: sobre datos sin parche en Llama acierta 98 % en la capa 4 pero 54 % en la 21 y 21 % en la 28. Por eso el chequeo de robustez es el de 2.5.

## 4. Resultados

En todas las tablas: % de las 112 preguntas en que el **probe de entrada**, en el último token, elige el idioma del parche. Entre paréntesis en la primera columna, en qué porcentaje el modelo contesta en ese idioma. Orden de los idiomas: francés / español / alemán.

### 4.1 Llama-3.2-3B-Instruct, promedio por tercio de la profundidad

| condición (contesta en L) | capas 1–9 | capas 10–18 | capas 19–28 |
|---|---|---|---|
| inglés, sin parche (0 / 0 / 0) | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| pregunta nativa (99 / 96 / 95) | 100 / 100 / 99 | 100 / 100 / 100 | 99 / 100 / 100 |
| Shared (100 / 99 / 99) | 70 / 99 / 94 | 87 / 90 / 84 | 54 / 93 / 80 |
| Question-3 (99 / 98 / 100) | 62 / 90 / 77 | 79 / 76 / 51 | 49 / 82 / 44 |
| D_lan (97 / 91 / 68) | 86 / 72 / 98 | 79 / 67 / 75 | 85 / 82 / 77 |
| Header-3 (100 / 99 / 100) | 0 / 33 / 5 | 21 / 5 / 28 | 32 / 30 / 40 |
| azar con la forma de Shared (0) | 1 / 0 / 1 | 0 / 0 / 0 | 1 / 0 / 0 |
| azar con la forma de Header-3 (0) | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |

### 4.2 Qwen3-4B-Instruct-2507, promedio por tercio de la profundidad

| condición (contesta en L) | capas 1–12 | capas 13–24 | capas 25–36 |
|---|---|---|---|
| inglés, sin parche (0 / 3 / 0) | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |
| pregunta nativa (99 / 97 / 97) | 100 / 100 / 99 | 100 / 100 / 99 | 99 / 100 / 99 |
| Shared (97 / 96 / 95) | 97 / 93 / 99 | 98 / 81 / 98 | 77 / 89 / 79 |
| Question-3 (96 / 96 / 92) | 77 / 53 / 45 | 84 / 21 / 78 | 36 / 41 / 44 |
| D_lan (93 / 93 / 92) | 99 / 100 / 100 | 86 / 96 / 100 | 75 / 97 / 96 |
| Header-3 (96 / 100 / 97) | 37 / 25 / 74 | 64 / 0 / 75 | 63 / 5 / 57 |
| azar con la forma de Shared (1 / 5 / 0) | 1 / 9 / 1 | 0 / 0 / 2 | 1 / 2 / 1 |
| azar con la forma de Header-3 (0 / 4 / 0) | 0 / 0 / 0 | 0 / 0 / 0 | 0 / 0 / 0 |

### 4.3 Robustez: rango sobre 10 remuestreos del ajuste

Probe de entrada elige L, último token. Capas L/4, L/2, 3L/4 y última.

**Llama** (capas 7 / 14 / 21 / 28)

| | fr | es | de |
|---|---|---|---|
| nativa | 99–100 / 97–99 / 93–100 / 98–100 | 100 / 100 / 96–100 / 100 | 99 / 99–100 / 99–100 / 96–99 |
| Shared | 33–80 / 46–70 / 40–51 / 62–72 | 100 / 77–88 / 80–88 / 94–99 | 73–98 / 68–90 / 65–74 / 88–94 |
| Header-3 | 0 / 0–11 / 11–21 / 57–75 | 98–100 / 0–4 / 9–20 / 50–68 | 0–9 / 4–75 / 10–29 / 79–93 |
| azar | 0–2 | 0–1 | 0–1 |

**Qwen** (capas 9 / 18 / 27 / 36)

| | fr | es | de |
|---|---|---|---|
| nativa | 100 / 100 / 99–100 / 97–100 | 100 / 100 / 99–100 / 99–100 | 99 / 99 / 98–99 / 96–99 |
| Shared | 94–99 / 98–100 / 79–87 / 68–76 | 93–100 / 55–75 / 86–95 / 84–90 | 97–100 / 100 / 89–93 / 66–75 |
| Header-3 | 2–79 / 18–76 / 62–77 / 27–70 | 3–97 / 0 / 0–2 / 4–37 | 0 / 38–85 / 52–87 / 71–97 |
| azar | 0–4 | 0–7 | 0–4 |

El mínimo de Shared supera al máximo de Header-3 en 8 de 12 celdas (idioma × capa) en Llama y en 9 de 12 en Qwen. Las celdas donde no lo hace están casi todas en la última capa.

### 4.4 Comparación con el test conductual del paper

Identificación de idioma (`resultados_q3_h3_v10.md`, sección 4): % de respuestas en que el modelo nombra el idioma del parche cuando se le pregunta en qué idioma está la pregunta.

| | Llama: conductual | Llama: probe de entrada, tercio medio | Qwen: conductual | Qwen: probe de entrada, tercio medio |
|---|---|---|---|---|
| Shared | 76 / 90 / 85 | 87 / 90 / 84 | 88 / 97 / 99 | 98 / 81 / 98 |
| Question-3 | 53 / 76 / 64 | 79 / 76 / 51 | 95 / 96 / 100 | 84 / 21 / 78 |
| Header-3 | 4 / 2 / 1 | 21 / 5 / 28 | 83 / 67 / 56 | 64 / 0 / 75 |

Las dos medidas son independientes (una es lo que el modelo dice, la otra lo que se lee en su residual) y coinciden en lo grueso: en Llama, Shared alto, Question-3 intermedio, Header-3 bajo; en Qwen, Header-3 también alto en francés y alemán, que es justo donde el test conductual ya salía ambiguo. La excepción es Question-3 en español en Qwen (96 conductual, 21 el probe).

## 5. Lectura

1. **Las dos variables son separables.** En el último token, el idioma de entrada y el de salida se leen por separado con 94–100 % de acierto donde difieren, desde las primeras capas, en los dos modelos. Los pesos de los dos probes para un mismo idioma son casi ortogonales (coseno de 0.07 a 0.12 en Llama, capa 28).
2. **Shared se lee como una entrada en el idioma destino.** 54–99 % en Llama y 77–99 % en Qwen según tercio e idioma, contra 0–9 % de un vector al azar de la misma norma. Queda por debajo de la pregunta nativa (99–100 %), sobre todo en francés en Llama y en el último tercio en los dos modelos.
3. **Header-3 cambia la salida y, bastante menos, la entrada.** Pero no la deja intacta: 0–40 % en Llama y 37–75 % en francés y alemán en Qwen. La predicción "Header-3 = inglés" se cumple solo en las capas tempranas y medias de Llama y en español en Qwen.
4. **En la última capa la diferencia entre formatos casi desaparece.** Todos los parches entrenados convergen a un estado parecido justo antes de emitir el primer token.
5. **Question-3 y D_lan se leen como entrada**, como predice su conducta. D_lan lo hace tanto o más que Shared.
6. **La resta** mueve el probe de entrada fuera del idioma solo en parte y de forma irregular (ver `resumen.md`); no la usaría como evidencia.

## 6. Límites

- **Un probe muestra que la información está en el residual, no que el modelo la use.** La evidencia es correlacional.
- **La lectura de los parches depende del probe.** Los rangos de 4.3 son anchos para las condiciones con parche (por ejemplo, Shared en francés en Llama, capa 7: de 33 a 80 %), y estrechos para la pregunta nativa y el azar. Los estados con parche están fuera de la distribución de entrenamiento del probe. Conviene reportar rangos o promedios por tercio, no una capa suelta.
- **Hay lecturas de una sola capa que no sé explicar.** En Llama, Header-3 en español se lee como español en 98–100 % en la capa 7 (con todos los remuestreos) y en 0–4 % en la capa 14.
- **El probe de salida solo es válido en el último tercio de las capas**, y en Qwen esa validez descansa solo en la comparación con la conducta bajo los parches (3.3), no en datos sin parche (3.2).
- **La "capa elegida" automática no es informativa.** En Llama cae en la última capa, donde la diferencia entre formatos es mínima; en Qwen (capa 9) sale de 20 ejemplos de validación. Usar las profundidades fijas y los tercios.
- **Tres redacciones de instrucción, todas en inglés**, elegidas sin revisión (quedó pendiente verlas con los resultados en mano).
- Un solo parche por idioma y modelo, como en el resto del paper.

## 7. Cómo entra en el paper

Sugerencia, a decidir:

- **Apéndice de estados internos:** la tabla de tercios de 4.1 y 4.2 (filas nativa, Shared, Question-3, Header-3, azar), la validación de 3.1 a 3.3 en dos o tres frases, y la tabla de rangos de 4.3 o una frase que la resuma.
- **Cuerpo:** una frase del tipo "linear probes trained to read the language of the input separately from the language of the output classify a Shared-patched English question as written in the target language in 54–99 % of cases, against 0–40 % for Header-3 in Llama (and up to 75 % in Qwen), while both make the model answer in that language". No afirmar que Header-3 deja la percepción intacta.
- **Limitations:** el probe es correlacional y su lectura de estados con parche depende del probe.

Lo que **no** sostiene este experimento: una doble disociación limpia entre Shared y Header-3. Si el texto del paper la da a entender, habría que matizarlo, en particular para Qwen.

## 8. Reproducción

```bash
cd experimentos/idiomas
M=/home/sagemaker-user/user-default-efs/modelos
bash algebra/run_probe.sh $M/Llama-3.2-3B-Instruct     # extraer, ajustar, parches, robustez, resumen
bash algebra/run_probe.sh $M/Qwen3-4B-Instruct-2507
```

Variables: `STAGES`, `LANGS`, `N_FIT` (200), `PILOTO=1` (100 preguntas, sin parches), `SMOKE=1`. La extracción son unas 15 000 generaciones cortas por modelo (unas 3 horas en una L40S compartida entre dos corridas). Las activaciones quedan en `algebra/runs/probe/<fam>/acts/` (varios GB, en `.gitignore`).

## 9. Qué cambió respecto del plan original

El plan se discutió antes de correr; estos cambios se hicieron durante la corrida, a la vista de los resultados del piloto, y por eso conviene tenerlos presentes al juzgar los números:

1. **Diagnóstico de "instrucción pierde"** (después del humo): el control de redacción no vista no detectaba un probe de salida que leyera el nombre del idioma.
2. **Pesos por decisión y elección de capa por ese diagnóstico** (después del piloto): el probe de salida acertaba el idioma real solo en 60 % de esos casos.
3. **Respuesta real generada en la etapa de parches**, para validar el probe de salida contra la conducta.
4. **Una sola regularización por posición y variable** (después de ver los parches del piloto): con una por capa, la lectura de Header-3 saltaba entre capas vecinas.
5. **Resumen por tercios y por las profundidades del paper**, en lugar de la capa elegida.
6. **Etapa de robustez** (bootstrap y grilla de regularización), cuando el clasificador de centroides resultó inválido como control.

Los cambios 2 y 4 se decidieron mirando lecturas de parches del piloto sobre las mismas 112 preguntas held-out. No cambian qué se mide ni tocan los parches, pero el diseño final no es ciego a esos datos.
