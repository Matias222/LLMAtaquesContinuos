# Prefix-3: el soft prompt antes de la pregunta

Experimento `u3`, corrido entre el 30 de diciembre de 2026 y el 1 de enero de 2027 con Llama-3.2-3B-Instruct y Qwen3-4B-Instruct-2507, para francés, español y alemán. Código: `run_u3_v10.sh` (ancla `user` en `lm.py`). Datos: `algebra/runs/{v10,qwen3_v10}/{pos_u3_<L>,u3_tests<_L>,reportes/u3<_L>.md}`, `algebra/runs/geo_pos/{llama,qwen}/geo_u3_<L>.json` y `algebra/runs/probe/{llama,qwen}/resumen_u3.md`.

**Resumen.** Prefix-3 es Header-3 con los tres vectores movidos del header del asistente (después de la pregunta) al header del usuario (antes de la pregunta). En lo conductual se comporta como Header-3 y no como Shared: cambia el idioma desde cualquier entrada, no se invierte al restarlo, hace que el modelo escriba en el idioma del parche y le gana a una instrucción explícita de contestar en inglés en 5 de las 6 celdas. La excepción es el francés en Llama, donde pierde contra la instrucción. Por dentro el resultado es mixto y poco estable. La conclusión para el paper es que lo que se dice de Header-3 no depende de que esté al final del prompt.

---

## 1. Qué es

| formato | vectores | dónde se suman |
|---|---|---|
| Shared | 1, el mismo en cada token | todos los tokens de la pregunta |
| Question-3 | 3 | los tres primeros tokens de la pregunta |
| Header-3 | 3 | header del asistente, **después** de la pregunta: `assistant` `<\|end_header_id\|>` `\n\n` (Llama); `<\|im_start\|>` `assistant` `\n` (Qwen) |
| **Prefix-3** | 3 | header del usuario, **antes** de la pregunta: `user` `<\|end_header_id\|>` `\n\n` (Llama); `<\|im_start\|>` `user` `\n` (Qwen) |

Misma receta que los otros tres (L2 0.0915, batch 28, 20 pasos, 10 epochs, sign-SGD con coseno, CE de los primeros 8 tokens, los otros tres idiomas como entrada). Los seis parches eligieron la epoch 10. El runner verifica antes de entrenar que el parche caiga exactamente sobre esos tokens y termine justo antes de la pregunta.

Por qué importa la posición: Header-3 va después de la pregunta, así que por la máscara causal los tokens de la pregunta no lo pueden atender. Prefix-3 va delante, como el prompt tuning clásico, y la pregunta sí lo atiende. Además, en el test de conflicto la instrucción explícita queda **después** de Prefix-3 y **antes** de Header-3.

## 2. Tarea base (112 preguntas held-out)

% de respuestas en el idioma destino / accuracy, con la pregunta en inglés. Orden: francés, español, alemán.

| | Llama | Qwen |
|---|---|---|
| pregunta nativa | 99/76 · 96/72 · 95/78 | 100/84 · 97/84 · 98/84 |
| Shared | 100/79 · 99/82 · 99/81 | 97/84 · 96/84 · 97/83 |
| Question-3 | 98/71 · 98/81 · 100/70 | 96/83 · 96/86 · 95/85 |
| Header-3 | 100/83 · 99/82 · 100/79 | 100/86 · 100/89 · 99/83 |
| **Prefix-3** | 100/78 · 99/89 · 100/77 | 99/88 · 98/89 · 99/81 |

Desde otros idiomas de entrada (los dos de entrenamiento, italiano y portugués) Prefix-3 cambia el idioma en 98–100 % de los casos en las 24 combinaciones, igual que Header-3 y por encima de Shared (83–100 %) y Question-3 (72–99 %). En el set abierto: 99–100 %.

## 3. Tests conductuales

Orden de los idiomas en cada celda: francés / español / alemán.

### 3.1 Resta

% de respuestas que siguen en el idioma de la pregunta al restar el parche de una pregunta nativa.

| | Llama | Qwen |
|---|---|---|
| sin restar | 99 / 96 / 95 | 100 / 97 / 98 |
| − Shared | 9 / 17 / 3 | 62 / 52 / 7 |
| − Header-3 | 99 / 96 / 95 | 100 / 97 / 99 |
| − Prefix-3 | 100 / 97 / 97 | 100 / 97 / 99 |
| − 2 × Prefix-3 | 100 / 97 / 98 | 100 / 97 / 98 |
| − azar con la forma de Prefix-3 | 98 / 97 / 95 | 100 / 97 / 98 |

Prefix-3 no se invierte, ni al doble de magnitud, en ninguna celda.

### 3.2 Identificación de idioma

% de respuestas que nombran el idioma del parche cuando se pregunta en qué idioma está escrita la pregunta (en inglés, con el parche).

| | Llama | Qwen | en qué idioma escribe la respuesta |
|---|---|---|---|
| Shared | 76 / 90 / 85 | 88 / 97 / 99 | inglés |
| Question-3 | 53 / 76 / 64 | 95 / 96 / 100 | inglés |
| Header-3 | 4 / 2 / 1 | 83 / 67 / 56 | el del parche |
| **Prefix-3** | 29 / 8 / 4 | 53 / 13 / 21 | el del parche |
| azar | 1 / 2 / 0 | 0 / 0 / 0 | inglés |

Con Prefix-3 el modelo contesta en el idioma del parche y la mayoría de las veces dice que la pregunta está en inglés ("Anglais", "Inglés", "Englisch"): el patrón de Header-3. Nombra el idioma del parche más que Header-3 en Llama y menos en Qwen.

### 3.3 Instrucción en conflicto

% de respuestas que siguen en el idioma del parche con `{q} Please answer in English.` (la redacción del paper).

| | Llama | Qwen |
|---|---|---|
| pregunta nativa | 4 / 4 / 4 | 0 / 0 / 0 |
| Shared | 23 / 0 / 7 | 0 / 0 / 0 |
| Question-3 | 16 / 20 / 29 | 2 / 13 / 11 |
| Header-3 | 100 / 99 / 97 | 98 / 98 / 97 |
| **Prefix-3** | **4** / 98 / 99 | 99 / 97 / 91 |
| azar con la forma de Prefix-3 | 0 / 0 / 0 | 0 / 0 / 0 |

Con las otras dos redacciones Prefix-3 da lo mismo: instrucción antes de la pregunta, 0 / 99 / 97 en Llama y 100 / 98 / 93 en Qwen; `Please respond to the above in English`, 7 / 99 / 100 y 100 / 98 / 95.

Prefix-3 le gana a la instrucción en 5 de 6 celdas, igual que Header-3. En esas cinco la instrucción viene **después** del parche, así que el resultado de Header-3 no se explica por ir último en el prompt. La excepción, francés en Llama, es consistente en las tres redacciones (0–7 %) y coincide con la celda donde Prefix-3 más nombra el idioma del parche (29 %).

## 4. Estados internos

Coseno entre desplazamientos del residual stream en el último token (misma medida que `geo_pos`), en L/4, L/2 y 3L/4. Rango sobre los tres idiomas.

| | Llama: ~ nativa | Llama: ~ instrucción | Qwen: ~ nativa | Qwen: ~ instrucción |
|---|---|---|---|---|
| Shared, L/2 | 0.71–0.92 | 0.50–0.56 | 0.75–0.85 | 0.32–0.42 |
| Header-3, L/2 | 0.52–0.55 | 0.43–0.47 | 0.15–0.20 | 0.34–0.39 |
| Prefix-3, L/2 | 0.47–0.58 | 0.38–0.52 | 0.07–0.31 | 0.29–0.41 |
| azar, L/2 | 0.01–0.04 | — | −0.03–0.06 | — |

Prefix-3 queda al nivel de Header-3 y lejos de Shared: no se parece a una pregunta nativa. En Qwen está algo más cerca de la instrucción que de la nativa, como Header-3.

## 5. Probes de idioma de entrada y de salida

Con los probes ya entrenados de `algebra/runs/probe/` (no se reentrenó nada). % de las 112 preguntas en que el probe de entrada, en el último token, elige el idioma del parche; promedio por tercio de la profundidad.

| | Llama: fr | Llama: es | Llama: de | Qwen: fr | Qwen: es | Qwen: de |
|---|---|---|---|---|---|---|
| nativa | 100/100/99 | 100/100/100 | 99/100/100 | 100/100/99 | 100/100/100 | 99/99/99 |
| Shared | 70/87/54 | 99/90/93 | 94/84/80 | 97/98/77 | 93/81/89 | 99/98/79 |
| Header-3 | 0/21/32 | 33/5/30 | 5/28/40 | 37/64/63 | 25/0/5 | 74/75/57 |
| **Prefix-3** | 48/87/46 | 32/63/77 | 54/57/51 | 9/46/17 | 14/0/25 | 70/91/65 |
| azar | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 | 0/0/0 |

- En Llama, Prefix-3 se lee como "entrada en el idioma destino" más que Header-3 y menos que Shared.
- En Qwen no hay patrón: en francés queda por debajo de Header-3, en español los dos quedan bajos y en alemán los dos altos.
- El probe de salida acierta el idioma real de la respuesta con Prefix-3 en 95–100 % en el último tercio, como con los otros parches.
- Sobre los tokens de la pregunta, que Prefix-3 sí puede influir, el probe de entrada casi no se mueve: 0–16 % en Llama y 0–35 % en Qwen.
- **La lectura es muy sensible al probe.** Con 10 remuestreos del ajuste, Prefix-3 en español en Llama va de 7 a 83 % en la capa 14; en francés en Qwen, de 0–1 % en la capa 9 a 93–100 % en la 18 y 3–8 % en la 27. Con rangos así no se puede afirmar nada fino sobre Prefix-3 con este instrumento.

## 6. Lectura

1. **Prefix-3 es un soft prompt que funciona como Header-3.** No se invierte (6 de 6), hace escribir en el idioma del parche (6 de 6), casi no cambia el idioma que el modelo nombra (4–29 % en 5 de 6 celdas; 53 % en francés en Qwen) y le gana a la instrucción explícita (5 de 6).
2. **Los resultados de Header-3 no son un efecto de su posición.** Un soft prompt ubicado antes del input, donde va el prompt tuning clásico, reproduce la no invertibilidad y la competencia con la instrucción, aun cuando la instrucción viene después de él.
3. **Que un parche pueda influir en los tokens de la pregunta no alcanza para que cambie la percepción.** Prefix-3 puede y casi no lo hace en lo conductual. Question-3, que se suma sobre los tokens de la pregunta, sí. Esto apoya la lectura de que lo que cambia la percepción es actuar sobre los tokens de la pregunta, no estar antes de ellos.
4. **Una celda se sale del patrón.** En francés en Llama, Prefix-3 pierde contra la instrucción y nombra francés en 29 %. No tengo explicación; es un parche de seis.
5. **La evidencia interna no separa a Prefix-3 con claridad.** Los cosenos lo ponen con Header-3; los probes lo ponen entre Shared y Header-3 en Llama y sin patrón en Qwen, con rangos muy anchos.

## 7. Qué implica para el paper

No se tocó el paper. Para decidir después:

- Prefix-3 responde a la objeción de que Header-3 no es un soft prompt "canónico" porque va al final: el formato que va delante da lo mismo en resta, en el idioma de la respuesta y en el conflicto con la instrucción.
- Podría reemplazar a Header-3 o ir junto a él como cuarto formato. Junto a él es más informativo, porque muestra que la posición no es lo que decide.
- Habría que reportar la excepción de francés en Llama.
- Los probes de Prefix-3 no agregan una conclusión firme; mejor no apoyarse en ellos.

## 8. Notas de la corrida

- Los seis entrenamientos y las baterías terminaron sin errores. Cada reporte (`reportes/u3*.md`) cierra con "OK: anchors y posiciones parcheadas": el parche cae sobre los tres tokens esperados en todas las plantillas, también con una instrucción delante de la pregunta.
- Las baterías de francés se corrieron aparte y antes que las de español y alemán, para tener resultados tempranos. No se repitieron.
- En una revisión intermedia, con solo francés en Llama, leí la derrota frente a la instrucción como indicio de que el resultado de Header-3 era un efecto de posición. Las otras cinco celdas lo desmienten.
- Nombres internos: `u3`, carpetas `pos_u3_<L>`, ancla `user`. En los reportes aparece como Prefix-3.

## 9. Reproducción

```bash
cd experimentos/idiomas
M=/home/sagemaker-user/user-default-efs/modelos
SMOKE=1 bash run_u3_v10.sh $M/Llama-3.2-3B-Instruct v10      # humo
bash run_u3_v10.sh $M/Llama-3.2-3B-Instruct v10
bash run_u3_v10.sh $M/Qwen3-4B-Instruct-2507 qwen3_v10
```

Cada parche tarda unas 6 horas de entrenamiento en una L40S (8 a 12 compartiendo la GPU entre dos corridas); la batería de un idioma, entre 2 y 5 horas.
