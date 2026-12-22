# Responsible NLP Research checklist — respuestas para el formulario de ARR

Armado el 19/12/2026 sobre `paper_acl/main.tex`. Las secciones citadas son las del PDF actual
(apéndices: B = Training details, C = Data details, H = Controls for the subtraction).
Si cambia la numeración del paper, hay que actualizar las referencias.

Regla del formulario: si la respuesta es "Yes", se cita la sección; si es "No", se justifica.
Fuente: https://aclrollingreview.org/responsibleNLPresearch

Decisiones tomadas: sin sección de Ethical considerations (A2 = No, con justificación);
licencias, cómputo, hiperparámetros y versiones agregados al Apéndice B; el uso de IA se
declara solo en el checklist (E1), sin sección de Acknowledgements.

---

## A. For every submission

**A1. Did you describe the limitations of your work?** — Yes

> Section "Limitations".

**A2. Did you discuss any potential risks of your work?** — No

> The paper is an analysis of how two publicly available models read their input embeddings. The intervention requires white-box access to the embedding layer of the model, and the vectors we release only change the language in which the model answers. We release no new model, and we do not see specific risks beyond those of the models we study.

## B. Did you use or create scientific artifacts? — Yes

**B1. Did you cite the creators of artifacts you used?** — Yes

> Section 2.1 (Llama 3.2 and Qwen3), Section 3.3 (Claude Opus 5, used to generate the question bank), and Section 3.4 (GlotLID).

**B2. Did you discuss the license or terms for use and/or distribution of any artifacts?** — Yes

> Appendix B ("Licenses and release").

**B3. Did you discuss if your use of existing artifacts was consistent with their intended use? For the artifacts you create, do you specify intended use?** — Yes

> Appendix B ("Licenses and release"): the models and GlotLID are used for research, in accordance with their licenses, and our code, question bank, and patches will be released for research purposes.

**B4. Did you discuss the steps taken to check whether the data contains any information that names or uniquely identifies individual people or offensive content?** — No

> The question bank consists of general-knowledge questions generated for this study (e.g., capitals, science, history, film). It contains no personal data beyond the names of public figures that are the answers to some questions, and no offensive content. All questions, translations, and target answers were reviewed by hand (Section 3.3, Appendix C).

**B5. Did you provide documentation of the artifacts, e.g., coverage of domains, languages, etc.?** — Yes

> Section 3.3 and Appendix C: the seven question categories and the six languages (English, French, Spanish, German, Italian, and Portuguese).

**B6. Did you report relevant statistics like the number of examples, details of train/test/dev splits, etc.?** — Yes

> Section 3.3: 700 questions in seven categories of 100, 588 for training and 112 held out for evaluation, and 99 open-ended prompts.

## C. Did you run computational experiments? — Yes

**C1. Did you report the number of parameters in the models used, the total computational budget, and computing infrastructure used?** — Yes

> Section 3.1 (models and their sizes) and Appendix B ("Compute and software").

**C2. Did you discuss the experimental setup, including hyperparameter search and best-found hyperparameter values?** — Yes

> Section 3.2 and Appendix B: all hyperparameter values, how they were chosen ("Hyperparameters"), and the checkpoint selection, which uses training questions only.

**C3. Did you report descriptive statistics about your results (e.g., error bars, summary statistics) and is it transparent whether you are reporting the max, mean, etc. or just a single run?** — Yes

> We train a single patch per language and model, and state it in the Limitations section. All results are percentages over 112 held-out questions (Sections 3.3 and 3.4). Paired comparisons use exact McNemar tests (Sections 4.1, 4.4.2, and 5), and the random-vector controls are reported over three seeds (Section 4.3 and Appendix H).

**C4. If you used existing packages, did you report the implementation, model, and parameter settings used?** — Yes

> Section 3.4 (GlotLID) and Appendix B ("Compute and software"): PyTorch 2.8.0, Transformers 4.56.1, Accelerate 1.10.1, and GlotLID v3.

## D. Did you use human annotators or research with human participants? — No

**D1–D5** — N/A

> No annotators or participants were recruited. The translations and target answers were reviewed by the authors.

## E. Did you use AI assistants in your research, coding, or writing? — Yes

**E1. If you used any AI assistants, did you include information about your use?** — Yes

> Section 3.3 states that the question bank and its translations were generated with Claude Opus 5 and reviewed by hand. We also used an AI assistant (Claude) for coding (experiment and analysis scripts), for literature search, and for writing assistance, which included reviewing the manuscript, suggesting edits, drafting parts of the appendix text and of the table captions, and formatting the paper. The authors verified all code, results, references, and text, and take full responsibility for the content.

---

## Pendientes antes de enviar

1. **C2 — confirmar el criterio.** El Apéndice B dice que λ y η₀ se eligieron "keeping the values with the lowest training loss". Lo escribí según tu respuesta ("creo"). Si en realidad miraste los resultados del held-out, hay que cambiar la frase y la respuesta de C2.
2. **C1 — cómputo total.** El apéndice reporta ~5 h por parche y ~90 horas de GPU para los 18 parches, y aclara que no incluye la evaluación ni las corridas preliminares. Si tenés una estimación del total, conviene agregarla.
3. **C1 — tamaño de la instancia.** El apéndice dice "one NVIDIA L40S GPU (48 GB), on an AWS SageMaker ml.g6e instance". Las ml.g6e de xlarge a 16xlarge tienen una GPU; las 12xlarge, 24xlarge y 48xlarge tienen 4 u 8. Confirmar que se usó una sola.
4. **B2/B3 — licencia de lo que se publica.** El apéndice dice que el código, el banco de preguntas y los parches se publican "for research purposes", sin nombrar una licencia. Se puede dejar así o elegir una (por ejemplo, MIT para el código y CC BY 4.0 para los datos).
5. **E1 — revisar la redacción.** Tiene que reflejar el uso real de la IA; ajustar si falta o sobra algo.
6. **Repositorio anónimo.** Si se adjunta código o datos al envío, tienen que estar anonimizados (sin nombres ni enlaces a cuentas personales).

## Datos verificados para estas respuestas

| Dato | Fuente |
|---|---|
| Llama-3.2-3B-Instruct: Llama 3.2 Community License | Model card en Hugging Face |
| Qwen3-4B-Instruct-2507: Apache 2.0 | Model card en Hugging Face |
| GlotLID: Apache 2.0 plus notices | Model card y repositorio |
| GlotLID v3 | `modelos/glotlid/model.bin` tiene 2.102 etiquetas; la model card asigna ese número a la v3 |
| ml.g6e: NVIDIA L40S, 48 GB | Página de instancias G6e de AWS |
| Versiones de PyTorch, Transformers y Accelerate | `requirements.txt`, confirmado por el autor |
