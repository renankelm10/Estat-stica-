# Q40–Q43 — Massa dos cookies (amostra-piloto, σ desconhecido → t de Student)

> Status: ⏳ aguardando gabarito oficial.

## Enunciado (literal)
**Texto-base:** A padaria-escola lançou um cookie e quer estimar sua massa média. Sem histórico, pesou uma amostra-piloto de 15 cookies (em gramas): 34,5; 40,1; 26,2; 31,7; 36,3; 35,7; 36,9; 32,7; 36,2; 40,4; 35,3; 36,7; 29,8; 25,2; 31,1. A padaria trabalha com 99% de confiança.

40. *(2 pts)* Qual é a oscilação típica da massa dos cookies na amostra-piloto?
41. *(2 pts)* Qual é o valor da distribuição adequada a essa situação que delimita a faixa central de 99%?
42. *(2 pts)* Qual é a margem de erro da estimativa da massa média com a amostra-piloto?
43. *(2 pts)* Qual é a maior massa média compatível com essa estimativa?

## Interpretação
- “Sem histórico” → σ desconhecido, só temos s da amostra → **t de Student**, gl = n − 1 = 14 (Aula 14).
- Dados do enunciado foram para a aba **Cookies**, tabela **tbCookies**, coluna `Massa (g)`.
- n = 15 · média = 33,92 g.

## Respostas (aba Gabarito, coluna B)
| Nº | Resposta | Fórmula |
|---|---|---|
| 40 | **4,47 g** (4,4725) | `=DESVPAD.A(tbCookies[Massa (g)])` |
| 41 | **t = 2,9768** | `=INV.T.BC(0,01;CONT.VALORES(tbCookies[Massa (g)])-1)` |
| 42 | **± 3,44 g** (3,4376) | `=INT.CONFIANÇA.T(0,01;B38;CONT.VALORES(tbCookies[Massa (g)]))` |
| 43 | **37,36 g** (37,3576) | `=MÉDIA(tbCookies[Massa (g)])+B40` |

## Pegadinhas / padrões
- “Sem histórico” / “amostra-piloto” → t, não z (com z daria 2,5758 e erro 2,97).
- “Distribuição adequada” = t de Student com gl = 14.
- DP **amostral** (DESVPAD.A).
- “Maior média compatível” = média + erro.
