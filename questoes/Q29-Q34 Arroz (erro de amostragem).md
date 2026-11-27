# Q29–Q34 — Porções de arroz (erro de amostragem, σ conhecido)

> Status: ✅ **6/6 corretas no gabarito oficial.**

## Enunciado (literal)
**Texto-base:** A nutricionista do restaurante universitário sabe, por anos de controle, que a oscilação típica do peso das porções de arroz servidas é de 18 g. Para avaliar a nova concha da linha de servir, pesou 20 porções sorteadas e obteve um peso médio de 212 g. A nutricionista trabalha com 95% de confiança.

29. *(1 pt)* Com a confiança adotada, a quantos desvios padrão da média ficam os limites da faixa central da curva?
30. *(2 pts)* Qual é a margem de erro, para mais ou para menos, da estimativa do peso médio das porções?
31. *(2 pts)* Qual é o menor peso médio das porções compatível com essa estimativa?
32. *(2 pts)* Se a nutricionista pesasse 80 porções, mantidas as demais condições, qual seria a nova margem de erro?
33. *(2 pts)* Se a nutricionista aceitasse 90% de confiança com as mesmas 20 porções, qual seria a margem de erro?
34. *(3 pts)* O contrato exige que o peso médio das porções seja de pelo menos 200 g. Considerando a estimativa com 95% de confiança, qual afirmação está correta?
    1. É certo que o peso médio das porções com a nova concha atende à meta, porque a média da amostra (212,0 g) é maior que 200 g.
    2. O intervalo correto vai de 176,7 g a 247,3 g, porque a margem de erro não depende do número de porções.
    3. Se a coleta fosse repetida muitas vezes, cerca de 5% dos intervalos calculados conteriam o peso médio das porções verdadeiro.
    4. 95% das porções individuais pesam entre 204,1 g e 219,9 g.
    5. Há 95% de chance de o peso médio das porções verdadeiro ser exatamente 212,0 g.
    6. O intervalo de 204,1 g a 219,9 g fica todo acima de 200 g, então a amostra indica que o peso médio das porções com a nova concha atende à meta.

## Interpretação
- “por anos de controle, oscilação típica 18 g” → **σ conhecido** → curva normal (z), `INT.CONFIANÇA.NORM` (Aula 14).
- 95% → α = 0,05; 90% → α = 0,10.

## Respostas (aba Gabarito, coluna B)
| Nº | Resposta | Fórmula |
|---|---|---|
| 29 | **1,96** DP | `=ABS(INV.NORMP.N(0,025))` |
| 30 | **± 7,89 g** | `=INT.CONFIANÇA.NORM(0,05;18;20)` |
| 31 | **204,11 g** (intervalo 204,11 a 219,89) | `=212-B28` |
| 32 | **± 3,94 g** (4× o n → metade do erro) | `=INT.CONFIANÇA.NORM(0,05;18;80)` |
| 33 | **± 6,62 g** | `=INT.CONFIANÇA.NORM(0,1;18;20)` |
| 34 | **Alternativa 6** | `=B29` → 204,11 > 200 |

Q34, por que as outras erram: 1 — “é certo” ignora a margem; 2 — 176,7–247,3 é 212 ± 1,96·18 (sem dividir por √n);
3 — são 95% dos intervalos, não 5%; 4 — o intervalo é da **média**, não das porções individuais;
5 — o intervalo não dá probabilidade de um valor exato.

## Pegadinhas / padrões
- σ “por anos de controle” = populacional conhecido → z, não t.
- Erro cai com √n: n × 4 → erro ÷ 2.
- Menos confiança → margem menor.
- Interpretação correta do IC: 95% dos intervalos de coletas repetidas contêm a média verdadeira.
