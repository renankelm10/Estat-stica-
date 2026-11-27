# P2 · Q03 — Gráfica, folders fora do padrão (binomial) · cód. 5324

> Aba `D-Lotes`, respostas em N2:N8. Status: ⏳ aguardando gabarito.

## Enunciado (resumo do aluno)
A gráfica registrou todos os lotes de 2026. Cada lote ocupa a impressora por 4 h; **20 exemplares** são sorteados para inspeção; registraram-se atolamentos, tempo entre atolamentos e espera até o acabamento.
Linha de **folders**: pelo histórico do fornecedor, P(exemplar fora do padrão) = **6 %**, independente. Comparar com os registros de 2026. **4 algarismos significativos**, probabilidades em %.

- 3-a) Histórico: P(exatamente 1 dos 20 fora do padrão)?
- 3-b) Histórico: P(no mínimo 3)?
- 3-c) Histórico: desvio-padrão do nº de exemplares fora do padrão por lote?
- 3-d) Registros: chance estimada de um exemplar de folder sair fora do padrão?
- 3-e) Com essa chance, pelo modelo adequado: P(no mínimo 3)?
- 3-f) Registros: % dos lotes de folders com no mínimo 3 fora do padrão?

## Interpretação
- n = 20 fixo, sucesso/fracasso, independente → **binomial** (`DISTR.BINOM`, Aula 11). As 4 h e os atolamentos são distratores (servem à Q04, Poisson/exponencial).
- “No mínimo 3” → 1 − F(2).
- DP binomial = √(n·p·q) (sem função; `RAIZ`).
- p̂ 2026 = média de `Defeituosos` dos folders ÷ 20 (= 1.634 defeituosos ÷ (890 lotes × 20)).

## Respostas (aba D-Lotes)
| Item | Célula | Resposta | Fórmula |
|---|---|---|---|
| cód. | N2 | 5324 | — |
| 3-a | N3 | **37,03 %** | `=DISTR.BINOM(1;20;0,06;FALSO)` |
| 3-b | N4 | **11,50 %** | `=1-DISTR.BINOM(2;20;0,06;VERDADEIRO)` |
| 3-c | N5 | **1,062** exemplar | `=RAIZ(20*0,06*0,94)` |
| 3-d | N6 | **9,180 %** | `{=MÉDIA(SE(tbGrafica[Material]="Folder";tbGrafica[Defeituosos]))/20}` |
| 3-e | N7 | **27,66 %** | `=1-DISTR.BINOM(2;20;N6;VERDADEIRO)` |
| 3-f | N8 | **29,66 %** (264 de 890) | `{=SOMA((tbGrafica[Material]="Folder")*(tbGrafica[Defeituosos]>=3))/CONT.SE(tbGrafica[Material];"Folder")}` |

## Armadilhas
- Função: `DISTR.BINOM` = `_xlfn.BINOM.DIST` (corrigido; `BINOMDIST` apareceria como DISTRBINOM).
- Só `tbGrafica` (5.000 lotes). Com as linhas escondidas: 1.117 folders, p̂ = 9,221 % e 29,54 % (errado).
- “No mínimo 3” = ≥ 3 → 1 − F(2), não 1 − F(3).
- 3-d é a chance **por exemplar** (÷ 20), não por lote.
