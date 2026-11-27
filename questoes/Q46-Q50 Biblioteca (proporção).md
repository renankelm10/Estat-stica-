# Q46–Q50 — Horário estendido da biblioteca (erro e tamanho de amostra para proporção)

> Status: ✅ **5/5 corretas no gabarito oficial.**

## Enunciado (literal)
**Texto-base:** A biblioteca central testou um horário estendido, até as 23h, durante um mês. Ao final, entrevistou 380 alunos sorteados, e 247 aprovaram o novo horário. A direção trabalha com 95% de confiança. (obs.: p = 247/380)

46. *(2 pts)* Qual é a margem de erro, para mais ou para menos, da estimativa do percentual de alunos que aprovam o horário estendido?
47. *(2 pts)* Qual é o menor percentual de aprovação compatível com essa estimativa?
48. *(2 pts)* Para uma nova pesquisa com erro de no máximo 3 pontos percentuais (e = 3%), usando o percentual de aprovação obtido como estimativa, quantos alunos devem ser entrevistados?
49. *(3 pts)* Se a direção preferir não usar o resultado anterior e se proteger no pior caso possível, quantos alunos devem ser entrevistados para o mesmo erro de 3 pontos percentuais (e = 3%)?
50. *(3 pts)* No pior caso e com erro de 3 pontos percentuais (e = 3%), quantos alunos seriam necessários se a direção exigisse 99% de confiança?

## Interpretação
- Proporção: p = 247/380 = **0,65**, q = 0,35, n = 380, z (95%) = 1,96.
- Erro: e = z·√(p·q/n). No Excel, `INT.CONFIANÇA.NORM` com σ = `RAIZ(p*q)` dá exatamente isso.
- Tamanho de amostra: n = z²·p·q/e² (Aula 14, “sem função no Excel”), arredondar para cima.
- Pior caso: p = q = 0,5 (maximiza p·q).

## Respostas (aba Gabarito, coluna B)
| Nº | Resposta | Fórmula |
|---|---|---|
| 46 | **± 4,80 p.p.** (0,04796) | `=INT.CONFIANÇA.NORM(0,05;RAIZ(0,65*0,35);380)` |
| 47 | **60,20 %** (65 % − 4,80 %) | `=0,65-B44` |
| 48 | **972 alunos** (971,04) | `=ARREDONDAR.PARA.CIMA((ABS(INV.NORMP.N(0,025))/0,03)^2*0,65*0,35;0)` |
| 49 | **1.068 alunos** (1.067,07) | `=ARREDONDAR.PARA.CIMA((ABS(INV.NORMP.N(0,025))/0,03)^2*0,5*0,5;0)` |
| 50 | **1.844 alunos** (1.843,03; z = 2,5758) | `=ARREDONDAR.PARA.CIMA((ABS(INV.NORMP.N(0,005))/0,03)^2*0,5*0,5;0)` |

Com z = 1,96 de tabela: 971,07 → 972 e 1.067,11 → 1.068 (mesmo resultado). Q50: z = 2,576 → 1.844 (igual); z = 2,58 → 1.849 (se a alternativa vier assim, é z arredondado).

## Pegadinhas / padrões
- Erro de proporção em **pontos percentuais**: 4,80 p.p., não 4,80 % de 65 %.
- e = 3% → usar 0,03.
- “Pior caso possível” / “sem usar o resultado anterior” → p = q = 0,5 → maior n.
- n sempre arredonda para cima (971,04 → 972).
- **50**: 99% → α/2 = 0,005 → z = 2,5758.
