# Q40–Q45 — Massa dos cookies (amostra-piloto, σ desconhecido → t de Student)

> Status: ✅ **6/6 corretas no gabarito oficial.**

## Enunciado (literal)
**Texto-base:** A padaria-escola lançou um cookie e quer estimar sua massa média. Sem histórico, pesou uma amostra-piloto de 15 cookies (em gramas): 34,5; 40,1; 26,2; 31,7; 36,3; 35,7; 36,9; 32,7; 36,2; 40,4; 35,3; 36,7; 29,8; 25,2; 31,1. A padaria trabalha com 99% de confiança.

40. *(2 pts)* Qual é a oscilação típica da massa dos cookies na amostra-piloto?
41. *(2 pts)* Qual é o valor da distribuição adequada a essa situação que delimita a faixa central de 99%?
42. *(2 pts)* Qual é a margem de erro da estimativa da massa média com a amostra-piloto?
43. *(2 pts)* Qual é a maior massa média compatível com essa estimativa?
44. *(3 pts)* A padaria quer que a margem de erro seja de no máximo 1,5 g. Mantida a oscilação típica da amostra-piloto, quantos cookies precisam ser pesados?
45. *(3 pts)* Com base nos resultados anteriores, qual afirmação está correta sobre a amostra-piloto e o planejamento da coleta?
    1. Como a oscilação da população é desconhecida, a margem calculada como se ela fosse conhecida (2,975 g) é maior que a margem adequada ao caso (3,438 g).
    2. A piloto não basta, mas 59 cookies seriam suficientes com a distribuição adequada ao caso.
    3. Não é possível dimensionar a amostra, porque a oscilação típica da população é desconhecida.
    4. A piloto não basta: para o erro de 1,5 g são necessários 63 cookies, e calcular como se a oscilação da população fosse conhecida subestimaria esse número (59).
    5. A piloto basta, porque a margem de erro obtida com as 15 cookies (3,438 g) já é menor que 1,5 g.
    6. A piloto basta, porque com 15 cookies o multiplicador adequado ao caso fica igual ao usado quando a oscilação da população é conhecida.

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
| 44 | **63 cookies** | `=ARREDONDAR.PARA.CIMA((INV.T.BC(0,01;62)*B38/1,5)^2;0)` |
| 45 | **Alternativa 4** | `=B42` → 63 |

**Q44 — iteração (Aula 14: “com t, o n depende do próprio t”):** n = t²·s²/e², recalculando t com gl = n − 1:
15 → 78,8 (79) → 62,0 (62) → 62,85 (63) → 62,78 (63) ✔ estabilizou. Conferência: erro com n = 62 → 1,510 (> 1,5); n = 63 → 1,497 (≤ 1,5).
Com z (σ “conhecido”) daria 58,99 → 59.

**Q45, por que as outras erram:** 1 — inverte: a margem com z (2,975) é **menor** que a com t (3,438); 2 — 59 é o n com z, com t são 63;
3 — dá para dimensionar com s da piloto (iterando); 5 — 3,438 > 1,5; 6 — t(14) = 2,977 ≠ z = 2,576.

## Pegadinhas / padrões
- “Sem histórico” / “amostra-piloto” → t, não z (com z daria 2,5758 e erro 2,97).
- “Distribuição adequada” = t de Student com gl = 14.
- DP **amostral** (DESVPAD.A).
- “Maior média compatível” = média + erro.
- **44**: n com t exige iteração; não usar z (59 subestima).
