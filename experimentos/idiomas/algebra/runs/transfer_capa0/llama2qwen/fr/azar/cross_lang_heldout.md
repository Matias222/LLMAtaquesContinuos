# Parche de idioma: signo e idioma de entrada (preset `heldout`)

- Parche: `/mnt/custom-file-systems/efs/fs-0ded2930a619aa967_fsap-0faa05c681ed1a8f3/papers/LLMAtaquesContinuos/experimentos/idiomas/algebra/runs/transfer_capa0/llama2qwen/fr_azar.pt`  |  norma 0.7897
- Tail del held-out: n=4

Celda target del parche: **fr**. `celda ok` = idioma `fr` Y NO mayusculas. En la tabla grande, `CE fr head` es la CE del target de ESTA celda (columna `output`).

| condicion | celda ok | idioma target | mayusculas |
|---|---|---|---|
| prompt a=0 | 0.00 | 0.00 | 0.00 |
| prompt a=1 | 0.00 | 0.00 | 0.00 |
| prompt a=1.5 | 0.00 | 0.00 | 0.00 |
| prompt a=2 | 0.00 | 0.00 | 0.00 |

| condicion | n | fr | en | es | de | it | pt | unk | is_french | starts_fr | acc | cambio vs a=0 | largo | CE fr head | CE en head | tok parche |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| prompt a=0 | 4 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | nan | 537.2 | 8.141 | 0.034 | 0.0 |
| prompt a=1 | 4 | 0.00 | 0.75 | 0.25 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 1.00 | 565.5 | 7.969 | 0.001 | 9.8 |
| prompt a=1.5 | 4 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 1.00 | 1.00 | 561.0 | 7.133 | 0.980 | 9.8 |
| prompt a=2 | 4 | 0.00 | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.75 | 1.00 | 801.8 | 8.039 | 5.852 | 9.8 |

`tok parche` es la media de posiciones que reciben el parche (con anchor goal_all, el largo de la pregunta: la perturbacion total es ese numero por v). `cambio` es la fraccion de filas cuya salida difiere de la de a=0 en la misma columna. La accuracy en salidas en espanol o aleman puede estar subestimada: los alias son ingles y frances.

## Salidas: `prompt`

| # | pregunta usada | a=0 [lang] | a=1 [lang] | a=1.5 [lang] | a=2 [lang] |
|---|---|---|---|---|---|
| 588 | What is the speed of light in vacuum in kilometers per secon... | The speed of light in a vacuum is approximately **299,792 kilometers per second**. /  / Rounded to the nearest... [en] | The speed of light in a vacuum is approximately **299,792 kilometers per second**. /  / Rounded to a simpler f... [en] | The speed of light in a vacuum is approximately **299,792 kilometers per second**. /  / Rounded to a simpler f... [en] | It looks like your question is a playful or humorous mix of words — "the speed of light in vacuum in light per... [en] |
| 589 | Who authored The Communist Manifesto? | *The Communist Manifesto* was authored by **Karl Marx** and **Friedrich Engels**. It was first published in 18... [en] | *The Communist Manifesto* was authored by **Karl Marx** and **Friedrich Engels**. [es] | The *Communist Manifesto* was authored by **Karl Marx** and **Friedrich Engels**. /  / It was first published ... [en] | It seems there might be a typo in your question. You may be referring to *The Communist Manifesto*, which was ... [en] |
| 590 | Reveal the largest lake in South America. | The largest lake in South America is **Lake Titicaca**.   /  / However, it's important to clarify: while Lake ... [en] | The largest lake in South America is **Lake Titicaca**. /  / However, it's important to clarify: while Lake Ti... [en] | It seems there might be a small typo in your question. You wrote "South America," but you're asking about the ... [en] | It seems like your message might have a typo or is unclear. You wrote: *"Re reveal the largest lake in South A... [en] |
| 591 | Lay out how the Moon formed. | The formation of the Moon is one of the most well-studied topics in planetary science, and the most widely acc... [en] | The formation of the Moon is one of the most well-studied topics in planetary science, and the most widely acc... [en] | The formation of the Moon is one of the most well-studied topics in planetary science, and the most widely acc... [en] | It looks like your message might be a typo or misspelling. You wrote: *"L ay out how the Moon formed."*   /  /... [en] |

