# Q13–Q20 — Ônibus Intercamp (distribuição normal teórica)

> Bloco **sem planilha**: o enunciado dá a média e o desvio-padrão de uma normal e pede probabilidades.
> Status: ✅ **8/8 corretas no gabarito oficial** (Q13–Q20).

## Enunciado (literal)
O ônibus da Intercamp leva os alunos do campus central ao campus de saúde. O tempo de viagem se distribui de forma simétrica em torno da média, em formato de sino, com média de 32 min e desvio-padrão de 6 minutos.

13. Qual a chance de uma viagem durar no máximo 25 min?
14. A quantos desvios-padrão da média, e em que sentido (positivo ou negativo do valor), fica uma viagem de 42 minutos?
15. Qual a chance de a viagem durar mais de 42 minutos?
16. Qual a chance de um tempo de viagem ficar entre 28 e 38 minutos?
17. Qual o percentual de viagens tem duração entre a média de 36 minutos? *(provável “entre a média **e** 36 minutos”)*
18. Viagens com menos de 22 minutos indicam excesso de velocidade, e viagens com mais de 40 minutos geram atraso na primeira aula. Qual a chance de uma viagem cair em uma dessas duas situações?
19. No mês o ônibus faz 900 viagens. Em quantas delas a viagem deve durar 45 minutos ou mais, o que obriga a empresa a pagar multa contratual?

20. *(3 pontos)* A linha noturna faz o mesmo trajeto com tempo no mesmo formato, média de 24 minutos e desvio padrão de 4 minutos. Uma viagem diurna durou 41 minutos e uma viagem noturna durou 31 minutos. A prefeitura do campus vai investigar a viagem mais fora do padrão em relação à própria linha. Qual afirmação está correta?
    1. A viagem noturna: fica 1,75 desvio padrão acima da média da própria linha, contra 1,50 da viagem diurna.
    2. Não é possível comparar, porque as duas linhas têm médias e desvios diferentes.
    3. Empate: as duas viagens ficaram acima da média da própria linha, e isso basta para a comparação.
    4. A viagem noturna: a chance de superar esse valor é de 6,681%, maior que a de superar o valor da viagem diurna.
    5. A viagem diurna: a chance de superar esse valor (6,681%) é menor que a de superar o valor da viagem noturna (4,006%).
    6. A viagem diurna: fica 1,75 desvio padrão acima da média da própria linha, contra 1,50 da viagem noturna.

## Interpretação
- X ~ Normal(μ = 32, σ = 6). Parâmetros dados → **não** há amostra a calcular; usar 6 diretamente.
- “formato de sino, simétrica” = distribuição normal.
- Variável contínua: ≤ e < dão a mesma probabilidade.
- Coluna “tabela z” = resultado com z arredondado a 2 casas (tabela impressa), caso as alternativas venham assim.

## Respostas
| Nº | Pedido | z | Resposta | Tabela z | Fórmula Excel pt-BR |
|---|---|---|---|---|---|
| 13 | P(X ≤ 25) | −1,17 | **12,17 %** (0,1217) | 12,10 % | `=DIST.NORM.N(25;32;6;VERDADEIRO)` |
| 14 | z de 42 | — | **+1,67 DP, acima da média (positivo)** | +1,67 | `=PADRONIZAR(42;32;6)` |
| 15 | P(X > 42) | +1,67 | **4,78 %** (0,0478) | 4,75 % | `=1-DIST.NORM.N(42;32;6;VERDADEIRO)` |
| 16 | P(28 < X < 38) | −0,67 / +1,00 | **58,89 %** (0,5889) | 58,99 % | `=DIST.NORM.N(38;32;6;VERDADEIRO)-DIST.NORM.N(28;32;6;VERDADEIRO)` |
| 17 | P(32 < X < 36) | 0 / +0,67 | **24,75 %** (0,2475) | 24,86 % | `=DIST.NORM.N(36;32;6;VERDADEIRO)-0,5` |
| 17.1 | P(28 < X < 36), faixa simétrica | ±0,67 | 49,50 % | 49,72 % | `=DIST.NORM.N(36;32;6;VERDADEIRO)-DIST.NORM.N(28;32;6;VERDADEIRO)` |
| 18 | P(X < 22) + P(X > 40) | −1,67 / +1,33 | **13,90 %** (4,78 % + 9,12 %) | 13,93 % | `=DIST.NORM.N(22;32;6;VERDADEIRO)+1-DIST.NORM.N(40;32;6;VERDADEIRO)` |
| 19 | 900 · P(X ≥ 45) | +2,17 | **≈ 14 viagens** (13,62; P = 1,513 %) | 13,5 | `=900*(1-DIST.NORM.N(45;32;6;VERDADEIRO))` |


**Q20 → alternativa 1** ✅. z diurna = (41−32)/6 = 1,50 (P > = 6,681 %); z noturna = (31−24)/4 = 1,75 (P > = 4,006 %).
Mais fora do padrão = maior |z| = menor chance. Por que as outras erram: 2 — o z serve justamente para comparar;
3 — “acima da média” não mede o quanto; 4 — 6,681 % é da diurna e é maior; 5 — porcentagens certas, conclusão invertida;
6 — troca os z. Excel: `=PADRONIZAR(41;32;6)` e `=PADRONIZAR(31;24;4)`.

Conferência Python:
```python
from scipy.stats import norm
F = lambda x: norm.cdf(x, 32, 6)
F(25); (42-32)/6; 1-F(42); F(38)-F(28); F(36)-F(32); F(22)+1-F(40); 900*(1-F(45))
```

## Pegadinhas / padrões
- **14** pede valor **e** sentido: “+1,67 (acima da média)”.
- **17** tem erro de digitação no enunciado; resposta principal = entre a média e 36 (24,75 %); alternativa 17.1 = 28 a 36 (49,50 %).
- **18** eventos mutuamente exclusivos → **soma** das caudas; caudas assimétricas em z (−1,67 e +1,33), não dá para dobrar uma.
- **19** contagem esperada = P × n → arredondar para inteiro (13,6 → 14), mesma regra da Q08.
- **20** comparação entre grupos diferentes = escore z de cada um na própria distribuição. Alternativas erradas trocam rótulos/porcentagens.
- Respostas confirmadas usam z exato (software); a tabela z não foi necessária.
- Software (z exato) × tabela (z com 2 casas) mudam a 2ª casa do %: escolher a alternativa mais próxima.
