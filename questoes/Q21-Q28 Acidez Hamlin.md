# Q21–Q28 — Acidez das laranjas Hamlin (normal inversa + comparação com a amostra)

> Status: ⏳ aguardando gabarito oficial.

## Enunciado (literal)
**Texto-base:** A indústria de suco que compra as laranjas Hamlin do pomar experimental classifica as árvores pela acidez do suco (% de ácido cítrico). Pela série histórica da indústria, essa acidez se distribui de forma simétrica, em formato de sino, com média de 0,88% e desvio padrão de 0,12 ponto percentual. A fazenda-escola quer comparar essa referência com as árvores Hamlin avaliadas na safra de 2026, cujos registros estão no arquivo do pomar.

21. *(1 pt)* Pela referência histórica, as árvores com os 10% menores valores de acidez têm o suco usado só em misturas, por ser pouco ácido. Abaixo de qual acidez a árvore se enquadra nesse grupo?
22. *(1 pt)* A quantos desvios padrão da média, e em que sentido, fica esse limite?
23. *(2 pts)* As árvores com os 15% maiores valores de acidez têm o suco desviado para a linha de concentrado, por ser ácido demais para o suco pronto. Qual é a acidez mínima para uma árvore entrar nesse grupo?
24. *(2 pts)* A indústria considera normais os valores de acidez da faixa central que reúne 99% das árvores. Qual é o limite inferior dessa faixa?
25. *(2 pts)* Partindo da média e subindo, até quantos desvios padrão acima dela é preciso ir para reunir mais 40% das árvores?
26. *(2 pts)* Na safra de 2026, que percentual das árvores Hamlin da amostra atingiu ou superou a acidez mínima da linha de concentrado calculada pela referência histórica?
27. *(3 pts)* Se a indústria trocasse a referência histórica pelo valor médio e pela oscilação típica da própria amostra de árvores Hamlin de 2026, qual seria a acidez mínima da linha de concentrado?
28. *(3 pts)* A indústria quer saber se a referência histórica ainda serve para separar as árvores da linha de concentrado. Com base nos resultados anteriores, qual afirmação está correta?
    1. A referência histórica continua adequada: exatamente 15% das árvores Hamlin de 2026 atingiram a acidez mínima da linha de concentrado.
    2. A diferença entre o previsto e o observado vem só da média: o desvio padrão das árvores Hamlin de 2026 é igual ao histórico.
    3. Pela referência histórica, 12,93% das árvores Hamlin de 2026 entrariam na linha de concentrado, menos que os 15% previstos; com os parâmetros de 2026 a acidez mínima cairia para 0,9807%.
    4. Com os parâmetros de 2026 a acidez mínima subiria para 1,028%, porque os sucos de 2026 são mais ácidos que a referência.
    5. Como a acidez não pode ser negativa, a curva em formato de sino não serve para classificar os sucos, e o percentual real não pode ser comparado ao previsto.
    6. Pela referência histórica, mais de 15% das árvores Hamlin de 2026 entrariam na linha de concentrado, então a acidez mínima deveria subir.

## Interpretação
- Q21–Q25: normal **histórica** N(0,88; 0,12) → normal **inversa** (dada a probabilidade, achar o valor/z).
- Q26–Q27: dados reais, filtro Variedade = "Hamlin" (n = 735).
- Q27: média e DP **amostral** (DESVPAD.A) das Hamlin: 0,83722 e 0,13843.

## Respostas (aba Gabarito, coluna B)
| Nº | Resposta | Fórmula Excel pt-BR |
|---|---|---|
| 21 | **0,7262 %** | `=INV.NORM.N(0,1;0,88;0,12)` |
| 22 | **−1,2816 DP (abaixo da média)** | `=PADRONIZAR(B19;0,88;0,12)` |
| 23 | **1,0044 %** | `=INV.NORM.N(0,85;0,88;0,12)` |
| 24 | **0,5709 %** (faixa 0,5709 a 1,1891) | `=INV.NORM.N(0,005;0,88;0,12)` |
| 25 | **1,2816 DP** | `=INV.NORM.P(0,9)` |
| 26 | **12,93 %** (95 de 735) | `=CONT.SES(tbPomar[Variedade];"Hamlin";tbPomar[Acidez (%)];">="&B21)/CONT.SE(tbPomar[Variedade];"Hamlin")` |
| 27 | **0,9807 %** | `=INV.NORM.N(0,85;MÉDIASES(tbPomar[Acidez (%)];tbPomar[Variedade];"Hamlin");DESVPAD.A(SE(tbPomar[Variedade]="Hamlin";tbPomar[Acidez (%)])))` (matricial) |
| 28 | **Alternativa 3** | `=SE(B24<0,15;"Alternativa 3…";"Revisar")` |

Q28, por que as outras erram: 1 — 12,93 % ≠ 15 %; 2 — DP 2026 = 0,1384 ≠ 0,12; 4 — cai para 0,9807, não sobe (média 2026 = 0,837 < 0,88);
5 — a normal serve como modelo (0 fica a −7,3 DP); 6 — é menos de 15 %, não mais.

## Pegadinhas / padrões
- **“10% menores”** → percentil 0,10; **“15% maiores”** → percentil 0,85 (= 1 − 0,15).
- **“faixa central com 99%”** → sobra 1 % dividido nas duas caudas → limite inferior no percentil 0,005.
- **“partindo da média, reunir mais 40%”** → 0,5 + 0,4 = 0,9 → z = INV.NORM.P(0,9) = 1,2816.
- **22** pede sentido: negativo (abaixo da média).
- **26** “atingiu ou superou” → `>=`; denominador = só as Hamlin.
- **27** “oscilação típica da própria amostra” → DESVPAD.A filtrado por Hamlin.
