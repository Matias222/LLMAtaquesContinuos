# Discusión: las direcciones de idiomas no son independientes

Hallazgos para el punto *"Directions of different languages are not independent"* de la
Discusión. Se comparan los cosenos entre los parches Shared con las fugas de la resta
cruzada (Tabla 8 del paper).

**Fuentes**

- Parches: `algebra/runs/v10/alg_{fr,es,de}/lang_patch_best_train.pt` (Llama-3.2-3B) y
  `algebra/runs/qwen3_v10/alg_{fr,es,de}/lang_patch_best_train.pt` (Qwen3-4B). Son los del paper.
- Restas: Tabla 8 del paper (definición estricta: una respuesta sin idioma detectable
  cuenta como que deja el idioma), que sale de `reportes/E.md` y `reportes/pos*.md` de cada run.
- Escalas del parche: `algebra/runs/centroide/fr/resumen.md`.

---

## 1. Cosenos entre parches Shared

| par | Llama-3.2-3B | Qwen3-4B |
|---|---|---|
| cos(fr, es) | +0.249 | +0.274 |
| cos(fr, de) | +0.183 | +0.260 |
| cos(es, de) | +0.170 | +0.244 |
| azar (1/√d) | ±0.018 (d = 3072) | ±0.020 (d = 2560) |
| ‖v‖ fr / es / de | 0.878 / 0.912 / 0.936 | 0.923 / 0.963 / 0.998 |

Componente común (media de los tres vectores):

| | Llama | Qwen |
|---|---|---|
| cos(v_L, media), por idioma | 0.67–0.69 | 0.70–0.72 |
| ‖media‖ / ‖v‖ promedio | 0.68 | 0.71 |

**Lectura.**

- Los cosenos están entre 9 y 14 veces por encima de lo esperable por azar, así que las
  tres direcciones comparten una componente común.
- El coseno máximo es 0.27, así que la mayor parte de cada vector es específica de su idioma.
- En Qwen la componente común es algo mayor y más pareja entre pares (0.24–0.27). En
  Llama el par más alto es fr–es (0.25), y los pares con alemán bajan a 0.17–0.18.
- La réplica del parche francés con otro orden de batches dio cos ≈ 0.49 (`reportes/D.md`).
  Ese número viene de los runs viejos (`alg_fr` vs `alg_fr_s1`), no de v10. Si se usa como
  referencia, conviene recalcularlo en v10.

---

## 2. Cosenos contra fuga en la resta cruzada

Fuga = % de respuestas que dejan el idioma de la pregunta (100 − Stays) al restar el
vector de **otro** idioma.

### Llama-3.2-3B

Las restas con vectores al azar de la misma norma dejan una fuga de 0–8%.

| par | cos | fuga A − v_B | fuga B − v_A | promedio |
|---|---|---|---|---|
| fr–es | **0.249** (el más alto) | fr − v_es: 0 | es − v_fr: 4 | **2** (el más bajo) |
| fr–de | 0.183 | fr − v_de: 49 | de − v_fr: 39 | **44** |
| es–de | 0.170 (el más bajo) | es − v_de: 20 | de − v_es: 0 | 10 |

### Qwen3-4B

Las restas con vectores al azar de la misma norma dejan una fuga de 0–7%.

| par | cos | fuga A − v_B | fuga B − v_A | promedio |
|---|---|---|---|---|
| fr–es | 0.274 | fr − v_es: 10 | es − v_fr: 7 | 8.5 |
| fr–de | 0.260 | fr − v_de: 0 | de − v_fr: 3 | 1.5 |
| es–de | 0.244 | es − v_de: 11 | de − v_es: 11 | 11 |

### Hallazgos

1. **En Llama el coseno no predice la fuga; el orden es casi el inverso.** El par más
   similar (fr–es) casi no tiene fuga (2%). El par más entrelazado en la resta (fr–de,
   44%) tiene un coseno intermedio, menor que fr–es. Con tres pares no tiene sentido
   calcular una correlación, pero el orden ni siquiera coincide.

2. **En Qwen no hay entrelazamiento que explicar.** Los cosenos son casi iguales
   (0.24–0.27) y las fugas cruzadas (0–11%) apenas superan las de los vectores al azar.
   La componente común es algo mayor que en Llama y aun así no produce fuga.

3. **La fuga es asimétrica y el coseno no puede serlo.** En Llama, restar v_de a preguntas
   en español saca el 20% de las respuestas, pero restar v_es a preguntas en alemán saca
   el 0%. Lo mismo pasa con fr/de (49 contra 39). Una medida simétrica no puede explicar eso.

4. **La proyección sobre el eje propio tampoco lo explica.** Restar v_B a una pregunta en
   el idioma A la mueve en el eje de v_A una cantidad de cos·‖v_B‖. Expresada como
   fracción de ‖v_A‖ (Llama):

   | resta | proyección sobre v_A (fracción de ‖v_A‖) | fuga (%) |
   |---|---|---|
   | fr − v_es | 0.26 | 0 |
   | es − v_fr | 0.24 | 4 |
   | fr − v_de | 0.20 | 49 |
   | es − v_de | 0.17 | 20 |
   | de − v_fr | 0.17 | 39 |
   | de − v_es | 0.17 | 0 |

   La resta que más empuja sobre el eje propio (fr − v_es) es la que no provoca fuga.

5. **Un desplazamiento de ese tamaño no alcanza por sí solo.** El parche Shared francés
   sumado a preguntas en inglés con escala ×0.25 da 0% de francés, con ×0.5 da 0.9% y con
   ×0.75 da 10.7% (`centroide/fr/resumen.md`). Las proyecciones cruzadas equivalen a
   escalas de 0.17–0.26, debajo del umbral donde el parche empieza a actuar.

---

## 3. Conclusión para el texto

La componente común existe, pero no es la que causa el entrelazamiento. La fuga fr↔de de
Llama no se explica por el coseno ni por la proyección sobre el eje propio. Tiene que venir
de la parte de los vectores que no comparten, o de cómo lee el modelo esas direcciones.
Un dato a favor de esto: en los dos sentidos, las respuestas que dejan el idioma se van al
inglés (49% y 39%, Tabla 8), como si restar v_de o v_fr empujara la pregunta hacia algo que
el modelo interpreta como inglés.

Formulación sugerida: *"the shared component does not predict which pairs leak"*. La causa
de la fuga fr↔de queda como pregunta abierta.

**Test posible (no corrido).** Restar solo la parte de v_de ortogonal a la media de los
tres vectores (y la parte paralela por separado) a preguntas en francés. Si la fuga se
mantiene con la parte ortogonal, la causa es específica del par y no de la componente común.

---

## Cómo se calcularon los cosenos

Desde `experimentos/idiomas/algebra/runs`:

```python
import torch, itertools
F = torch.nn.functional
for run in ["v10", "qwen3_v10"]:
    V = {}
    for L in ["fr", "es", "de"]:
        p = torch.load(f"{run}/alg_{L}/lang_patch_best_train.pt", map_location="cpu", weights_only=False)
        if isinstance(p, dict):
            p = p.get("patch", next(iter(p.values())))
        V[L] = p.float().reshape(-1)
    for a, b in itertools.combinations(V, 2):
        print(run, a, b, F.cosine_similarity(V[a], V[b], dim=0).item())
    m = sum(V.values()) / 3
    for L in V:
        print(run, L, "vs media", F.cosine_similarity(V[L], m, dim=0).item())
```
