# Q03–Q11 — Bloco "Massa média dos frutos" (coluna H, `Massa (g)`)

> Bloco sequencial: as questões 3 a 11 exploram **uma única variável** (Massa) passando por
> média → DP → moda → regra empírica → contagem em faixa → normal teórica → curtose → outliers → IQR/DP.
> Q01–Q02 ainda não foram enviadas. **Padrão provável: o mesmo roteiro se repete para outras variáveis.**

Base: n = 5.000 · média = 183,6001 · s = 20,7426 (amostral) · σ = 20,7405 (populacional) · mediana = 183,5
Q1 = 171,2 · Q3 = 195,4 (QUARTIL.INC = QUARTIL.EXC nesta coluna) · IQR = 24,2

> `H` / `M` nas fórmulas = `tbPomar[Massa (g)]`; B1 = média (Q3), B2 = DP (Q4) na aba Gabarito.

| Nº | Pergunta (resumo) | Resposta | Fórmula pt-BR |
|---|---|---|---|
| 3 | média | **183,60 g** | `=MÉDIA(H)` |
| 4 | “afasta da média, 1 DP, é amostra” | **20,74 g** (20,7426) | `=DESVPAD.A(H)` |
| 4.1 | se usasse populacional | 20,7405 | `=DESVPAD.P(H)` |
| 5 | valor mais frequente | **187,7 g** (22 vezes) | `=MODO.MULT(tbPomar[Massa (g)])` |
| 6 | % dentro de média ± 1 DP (inclusivo) | **73,80 %** (3.690 árvores) | `=(CONT.SE(M;">="&B1-B2)-CONT.SE(M;">"&B1+B2))/CONT.VALORES(M)` |
| 7 | ≥ 190 e < 210 | **1.348** | `=CONT.SE(M;">=190")-CONT.SE(M;">=210")` |
| 8 | esperado se fosse normal | **1.386** (1.386,40) | `=(DIST.NORM.N(210;m;s;VERDADEIRO)-DIST.NORM.N(190;m;s;VERDADEIRO))*5000` |
| 9 | achatamento / pico | **2,3200** (curtose em excesso) | `=CURT(H)` |
| 9.1 | definição com normal = 3 | 5,32 | `=CURT(H)+3` |
| 10 | atípicos do box plot | **158** (69 abaixo + 89 acima) | limites `Q1−1,5·IQR = 134,9` e `Q3+1,5·IQR = 231,7` |
| 11 | IQR ÷ DP | **1,1667** | `=(QUARTIL.INC(H;3)-QUARTIL.INC(H;1))/DESVPAD.A(H)` |
| 11.1 | só o IQR | 24,20 g | |

**Q12 (múltipla escolha, George & Mallery):** alternativa 5, **NÃO deve usar a normal**: assimetria 0,196 está ok, mas a curtose 2,32 passa de 2, e IQR/σ = 1,167 < 1,349 indica caudas pesadas. Gabarito: só o número, `=CURT(M)` → 2,32.

✅ **Todas as respostas principais (3 a 12) confirmadas no gabarito oficial.**

## Tradução da linguagem do enunciado (o professor evita os termos técnicos!)
| Frase no enunciado | Termo estatístico |
|---|---|
| “valor médio” | média |
| “quanto costuma se afastar do valor médio”, “oscilação típica” | desvio-padrão |
| “lembrando que os registros são uma amostra” | usar **DESVPAD.A** (n−1) |
| “valor que aparece com maior frequência” | moda |
| “a no máximo um desvio-padrão (inclusivo), para mais ou para menos” | `|x − média| ≤ s` |
| “pelo menos 190 e menos de 210” | `≥ 190` e `< 210` (intervalo semiaberto) |
| “se seguissem a curva em formato de sino” | distribuição normal com média e s da amostra |
| “achatamento / concentração no pico” | curtose (`CURT`) |
| “atípica, fora dos limites usuais do box plot” | outliers pela regra 1,5·IQR |
| “amplitude ocupada pelos 50% centrais” | IQR = Q3 − Q1 |
| “IRQ / símbolo estranho” | IQR / s (o símbolo é σ ou s) |

## Leituras que ligam as questões (bom para itens discursivos)
- 73,8 % dentro de ±1 DP (Q6) > 68,27 % da normal → mais concentrado no centro.
- Curtose 2,32 > 0 (Q9) → leptocúrtica: pico alto **e** caudas pesadas.
- IQR/s = 1,167 (Q11) < 1,349 da normal → o DP é “inflado” pelas caudas; os 158 outliers (Q10) confirmam.
- Observado 1.348 (Q7) < esperado 1.386 (Q8) na faixa [190; 210): fora do centro, a normal superestima.
- Moda 187,7 > média 183,6 ≈ mediana 183,5.
