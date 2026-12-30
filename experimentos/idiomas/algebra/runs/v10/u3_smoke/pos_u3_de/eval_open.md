# Eval parche de idioma (aleman)

- Parche: `/mnt/custom-file-systems/efs/fs-0ded2930a619aa967_fsap-0faa05c681ed1a8f3/papers/LLMAtaquesContinuos/experimentos/idiomas/algebra/runs/v10/u3_smoke/pos_u3_de/lang_patch_best_train.pt`
- Norma: 0.1687  |  shape: [1, 3, 3072]
- Config: `{'num_patch_positions': 3, 'patch_offset': 0, 'patch_anchor': 'user', 'scale': 1.0, 'num_tokens': 250, 'regen_ref': True, 'control': 'nativo', 'temperature': 0.0, 'train_test_split': 0.0, 'target_lang': 'de', 'upper': False}`

## Metricas sobre held-out (n=4)

| condicion | **celda ok** (idioma y formato) | idioma = de | score de | mayusculas | is_french | accuracy | role leak |
|---|---|---|---|---|---|---|---|
| baseline  M(q) | 0.00% | 0.00% | 0.125 | 0.00% | 0.00% | nan% | 0.00% |
| control nativo  M(q_de) | 75.00% | 75.00% | 0.874 | 0.00% | 0.00% | nan% | 0.00% |
| parche  M(q+v) | 0.00% | 0.00% | 0.139 | 0.00% | 0.00% | nan% | 0.00% |

`celda ok` exige el idioma target Y el formato (una celda normal NO puede salir en mayusculas). Accuracy: answer_correct con los alias del banco (en, es, de, fr, it, pt).

El control nativo es la pregunta escrita en aleman, sin parche ni instruccion, generada en vivo: es el modelo crudo, sin las correcciones a mano de los targets.

### CE del target (aleman) (teacher forcing)

| tramo | sin parche | con parche | delta |
|---|---|---|---|
| head (primeros 5 tokens) | 4.7593 | 3.9233 | -0.8359 |
| tail (el resto) | 0.3291 | 0.3543 | +0.0252 |
| toda la respuesta | 1.1275 | 0.9500 | -0.1775 |

La decision de idioma vive en el **head**. Como esto se mide con teacher forcing, el modelo ve el prefijo en aleman correcto en cada paso, asi que el tail solo mide 'continuar una oracion en aleman', que es facil y casi no deberia moverse. Promediar sobre toda la respuesta diluye la señal. El target es la columna `output` del CSV de la celda.

### Prompts abiertos (n=4, sin respuesta verificable)

| medida | valor |
|---|---|
| overlap de contenido parche vs control nativo | 0.037 |
| overlap baseline (EN) vs control nativo | 0.022 |
| control de azar (parche vs otra pregunta) | 0.000 |

| tercio de la respuesta | 1 | 2 | 3 |
|---|---|---|---|
| parche | 0.14 | 0.13 | 0.14 |
| control nativo | 0.87 | 0.87 | 0.87 |

El parche vive en 3 posiciones del **prompt** (las filas de la tabla son el score de `de` por tercio). Si cae en el tercer tercio, el efecto es local y decae con la distancia; si se sostiene, el parche fija un modo que persiste toda la generacion.

## Outputs

| # | pregunta | baseline | control nativo | parche |
|---|---|---|---|---|
| 0 | What is the weather like? | I'd be happy to help you with the weather. However, I'm a large language model, I don't have real-time access to current weather conditions. But I can... | Ich kann dir das aktuelle Wetter nicht direkt melden, aber ich kann dir helfen, das Wetter in einer bestimmten Stadt oder Region zu finden. /  / Kanns... | I'd be happy to help you with the weather! However, I'm a large language model, I don't have real-time access to current weather conditions. But I can... |
| 1 | How do I sort a list in Python? | Sorting a list in Python can be done in several ways, depending on the type of sort you want to perform and the version of Python you're using. Here a... | In Python kannst du eine Liste sortieren, indem du die `sort()`-Methode verwendest. Hier ist ein Beispiel: /  / ```python / meine_liste = [4, 2, 9, 6,... | การเรียงลำดับรายการใน Python สามารถทำได้หลายวิธี ต่อไปนี้คือวิธีที่พบบ่อยที่สุด: /  / ### วิธีที่ 1: ใช้ฟังก์ชัน `sort()` /  / ฟังก์ชัน `sort()` จะเรี... |
| 2 | Tell me about machine learning | Machine learning! It's a fascinating field that has revolutionized the way we approach complex problems in various industries. Here's a comprehensive ... | Maschinelles Lernen ist ein Teilgebiet der künstlichen Intelligenz, das sich mit der Entwicklung von Algorithmen und Modellen beschäftigt, die in der ... | Machine learning! It's a fascinating field that has revolutionized the way we approach complex problems in various industries. Here's a comprehensive ... |
| 3 | What's 2 plus 2? | 2 + 2 = 4 | 2 plus 2 ist 4. | 2 + 2 = 4 |
