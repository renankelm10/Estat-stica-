# P2 · Q05 — Gráfica, alvura do papel (normal + erro de amostragem) · cód. 8962

> Aba `D-Lotes`, respostas em N16:N26. Status: ⏳ aguardando gabarito.

## Enunciado (resumo do aluno)
Registro completo dos lotes de 2026 = **população**. Variável: **Alvura (%)**. Além do registro, 20 amostras de 10 lotes
(aba `D-A Alvura`, tabela `tbAmAlvura`). 4 algarismos significativos, probabilidades em %.

- 5-a) Desvio-padrão da alvura no registro completo.
- 5-b) % de lotes a no máximo 1 DP (inclusivo) da média.
- 5-c) Pela normal (média e DP do registro), % com alvura de no máximo 82 % (digitado “825”: o 5 é o % sem Shift).
- 5-d) % entre 84 e 87.
- 5-e) 5 % de maior alvura: a partir de qual valor?
- 5-f) Indicador de achatamento (curtose).
- 5-g) Amostra nº 8, σ do registro tratado como conhecido: limite inferior do IC 95 %.
- 5-h) σ do registro conhecido: quantos lotes para erro de 0,8 com 95 %?
- 5-i) Só com a amostra nº 8 (σ desconhecido): margem de erro com 95 %?
- 5-j) Só com s da amostra nº 8: quantos lotes para erro máximo de 0,8 com 95 %?

## Respostas (aba D-Lotes) · `A` = `tbGrafica[Alvura (%)]`
| Item | Célula | Resposta | Fórmula |
|---|---|---|---|
| cód. | N16 | 8962 | — |
| 5-a | N17 | **1,965** | `=DESVPAD.P(A)` (população!) |
| 5-b | N18 | **72,20 %** (3.610) | `=(CONT.SE(A;">="&MÉDIA(A)-N17)-CONT.SE(A;">"&MÉDIA(A)+N17))/CONT.VALORES(A)` |
| 5-c | N19 | **6,557 %** | `=DIST.NORM.N(82;MÉDIA(A);N17;VERDADEIRO)` |
| 5-d | N20 | **53,79 %** | `=DIST.NORM.N(87;MÉDIA(A);N17;VERDADEIRO)-DIST.NORM.N(84;MÉDIA(A);N17;VERDADEIRO)` |
| 5-e | N21 | **88,19** | `=INV.NORM.N(0,95;MÉDIA(A);N17)` |
| 5-f | N22 | **1,027** | `=CURT(A)` |
| 5-g | N23 | **83,07** | `{=MÉDIA(SE(tbAmAlvura[Amostra]=8;tbAmAlvura[[Valor 1]:[Valor 10]]))-INT.CONFIANÇA.NORM(0,05;N17;10)}` |
| 5-h | N24 | **24 lotes** (23,18) | `=ARREDONDAR.PARA.CIMA((ABS(INV.NORMP.N(0,025))*N17/0,8)^2;0)` |
| 5-i | N25 | **± 1,254** | `{=INT.CONFIANÇA.T(0,05;DESVPAD.A(SE(tbAmAlvura[Amostra]=8;tbAmAlvura[[Valor 1]:[Valor 10]]));10)}` |
| 5-j | N26 | **21 lotes** | `{=ARREDONDAR.PARA.CIMA((INV.T.BC(0,05;20)*DESVPAD.A(SE(tbAmAlvura[Amostra]=8;…))/0,8)^2;0)}` |

5-j, iteração (s₈ = 1,7534): 10 → 24,58 (25) → 20,46 (21) → 20,90 (21) ✔ gl = 20. Conferência: n = 20 → erro 0,821 (> 0,8); n = 21 → 0,798.

Média do registro = 84,96 · amostra 8: média 84,29, erro 1,218.

## Armadilhas
- “Trate a produção como população” → `DESVPAD.P` (1,9650) e não `DESVPAD.A` (1,9652): na 4ª casa dá igual, mas a função é outra.
- Amostra 8: só `tbAmAlvura[[Valor 1]:[Valor 10]]`. Com as colunas escondidas L:P a média cairia para 80,79.
- 5-h usa z (σ conhecido); 5-i e 5-j usam t com s da amostra 8 (`DESVPAD.A`).
- “825” no 5-c é **82%** digitado sem Shift (5 = %). Ler números com 5 no fim com desconfiança.
