# P2 · Q05 — Gráfica, alvura do papel (normal + erro de amostragem) · cód. 8962

> Aba `D-Lotes`, respostas em N16:N26. Status: ⏳ a–g feitos; h–j aguardando enunciado.

## Enunciado (resumo do aluno)
Registro completo dos lotes de 2026 = **população**. Variável: **Alvura (%)**. Além do registro, 20 amostras de 10 lotes
(aba `D-A Alvura`, tabela `tbAmAlvura`). 4 algarismos significativos, probabilidades em %.

- 5-a) Desvio-padrão da alvura no registro completo.
- 5-b) % de lotes a no máximo 1 DP (inclusivo) da média.
- 5-c) Pela normal (média e DP do registro), % com alvura de no máximo 82,5 (enunciado digitado “825”).
- 5-d) % entre 84 e 87.
- 5-e) 5 % de maior alvura: a partir de qual valor?
- 5-f) Indicador de achatamento (curtose).
- 5-g) Amostra nº 8, σ do registro tratado como conhecido: limite inferior do IC 95 %.

## Respostas (aba D-Lotes) · `A` = `tbGrafica[Alvura (%)]`
| Item | Célula | Resposta | Fórmula |
|---|---|---|---|
| cód. | N16 | 8962 | — |
| 5-a | N17 | **1,965** | `=DESVPAD.P(A)` (população!) |
| 5-b | N18 | **72,20 %** (3.610) | `=(CONT.SE(A;">="&MÉDIA(A)-N17)-CONT.SE(A;">"&MÉDIA(A)+N17))/CONT.VALORES(A)` |
| 5-c | N19 | **10,51 %** | `=DIST.NORM.N(82,5;MÉDIA(A);N17;VERDADEIRO)` |
| 5-d | N20 | **53,79 %** | `=DIST.NORM.N(87;MÉDIA(A);N17;VERDADEIRO)-DIST.NORM.N(84;MÉDIA(A);N17;VERDADEIRO)` |
| 5-e | N21 | **88,19** | `=INV.NORM.N(0,95;MÉDIA(A);N17)` |
| 5-f | N22 | **1,027** | `=CURT(A)` |
| 5-g | N23 | **83,07** | `{=MÉDIA(SE(tbAmAlvura[Amostra]=8;tbAmAlvura[[Valor 1]:[Valor 10]]))-INT.CONFIANÇA.NORM(0,05;N17;10)}` |

Média do registro = 84,96 · amostra 8: média 84,29, erro 1,218.

## Armadilhas
- “Trate a produção como população” → `DESVPAD.P` (1,9650) e não `DESVPAD.A` (1,9652): na 4ª casa dá igual, mas a função é outra.
- Amostra 8: só `tbAmAlvura[[Valor 1]:[Valor 10]]`. Com as colunas escondidas L:P a média cairia para 80,79.
- “825” no 5-c é 82,5 (com 825 daria 100 %).
