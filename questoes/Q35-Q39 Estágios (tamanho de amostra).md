# Q35–Q39 — Deslocamento dos estagiários (tamanho de amostra, σ conhecido)

> Status: ✅ **5/5 corretas no gabarito oficial.**

## Enunciado (literal)
**Texto-base:** A central de estágios quer estimar o tempo médio de deslocamento dos estagiários até o local de estágio. O cadastro completo do ano passado mostrou que a oscilação típica desse tempo é de 14 minutos, valor que será mantido. A estimativa deve ter erro máximo de 2 minutos, para mais ou para menos, com 95% de confiança.

35. *(1 pt)* Com a confiança exigida, a quantos desvios padrão da média ficam os limites da faixa central da curva?
36. *(2 pts)* Quantos estagiários precisam responder à pesquisa?
37. *(2 pts)* Se o erro máximo aceito caísse para 1 minuto, quantos estagiários precisariam responder?
38. *(2 pts)* Mantido o erro de 2 minutos, quantos estagiários seriam necessários com 90% de confiança?
39. *(3 pts)* Cada questionário respondido custa R$ 8,00 em brindes e o orçamento é de R$ 2.000,00. Usando todo o orçamento, com 95% de confiança, qual é o menor erro máximo possível para a estimativa?

## Interpretação
- “cadastro completo” → σ populacional conhecido = 14 → z.
- Pede n, não erro: sem função no Excel → `n = z²·σ²/e²` e **arredondar para cima** (`ARREDONDAR.PARA.CIMA`, Aula 14).

## Respostas (aba Gabarito, coluna B)
| Nº | Resposta | Fórmula |
|---|---|---|
| 35 | **1,96** DP | `=ABS(INV.NORMP.N(0,025))` |
| 36 | **189** (188,23) | `=ARREDONDAR.PARA.CIMA(B33^2*14^2/2^2;0)` |
| 37 | **753** (752,93) | `=ARREDONDAR.PARA.CIMA(B33^2*14^2/1^2;0)` |
| 38 | **133** (132,57) | `=ARREDONDAR.PARA.CIMA(INV.NORMP.N(0,05)^2*14^2/2^2;0)` |
| 39 | **± 1,74 min** (1,7354; n = 2000/8 = 250) | `=INT.CONFIANÇA.NORM(0,05;14;2000/8)` |

Com z de tabela (1,96 e 1,645) os resultados são os mesmos.

## Pegadinhas / padrões
- n sempre arredonda **para cima** (188,23 → 189, nunca 188).
- Erro pela metade → n × 4 (189 → 753, não 378).
- Menos confiança → n menor.
- **39** inverte o problema: o orçamento fixa n (R$ 2.000 ÷ R$ 8 = 250) e pede o erro → `INT.CONFIANÇA.NORM`.
