# P2 · Q04 — Gráfica, espera dos cartazes (uniforme contínua) · cód. 6768

> Aba `D-Lotes`, respostas em N9:N15. Status: ⏳ aguardando gabarito.

## Enunciado (resumo do aluno)
Mesmo texto-base da gráfica (lotes de 4 h, 20 exemplares, atolamentos, espera até o acabamento).
Procedimento da linha de **cartazes**: cada lote aguarda **entre 30 e 50 min**, qualquer tempo igualmente provável. Comparar com os registros de 2026. **4 algarismos significativos**, probabilidades em %.

- 4-a) Procedimento: P(aguardar no máximo 33 min)?
- 4-b) Procedimento: desvio-padrão do tempo de espera?
- 4-c) Procedimento: tempo superado por só 10 % dos lotes?
- 4-d) Registros: amplitude dos tempos de espera dos cartazes?
- 4-e) Com os limites observados, pelo modelo adequado: P(mais de 44 min)?
- 4-f) Registros: % dos lotes de cartazes com espera > 44 min?

## Interpretação
- “Igualmente provável entre a e b” → **uniforme contínua** (Aula 12). **Sem função no Excel**: fórmulas manuais.
  P(x ≤ c) = (c − a)/(b − a) · σ = (b − a)/√12 · percentil p: a + p·(b − a).
- “Superado por só 10 %” → percentil 90.
- Registros de cartazes: mínimo 25, máximo 55 (n = 930) → modelo U(25; 55) no 4-e.
- “Mais de 44” → > 44 (3 lotes têm exatamente 44 e ficam fora).

## Respostas (aba D-Lotes)
| Item | Célula | Resposta | Fórmula |
|---|---|---|---|
| cód. | N9 | 6768 | — |
| 4-a | N10 | **15,00 %** | `=(33-30)/(50-30)` |
| 4-b | N11 | **5,774 min** | `=(50-30)/RAIZ(12)` |
| 4-c | N12 | **48 min** | `=30+0,9*(50-30)` |
| 4-d | N13 | **30 min** (55 − 25) | `{=MÁXIMO(SE(tbGrafica[Material]="Cartaz";tbGrafica[Espera (min)]))-MÍNIMO(SE(…))}` |
| 4-e | N14 | **36,67 %** | `{=(MÁXIMO(SE(tbGrafica[Material]="Cartaz";tbGrafica[Espera (min)]))-44)/N13}` |
| 4-f | N15 | **37,20 %** (346 de 930) | `{=SOMA((tbGrafica[Material]="Cartaz")*(tbGrafica[Espera (min)]>44))/CONT.SE(tbGrafica[Material];"Cartaz")}` |

## Armadilhas
- Procedimento (30–50) ≠ registros (25–55): 4-e usa os limites **observados**.
- `MÁXIMO`/`MÍNIMO` não aparecem nos slides das Aulas 09–14 (amplitude é do 1º bim; o slide da uniforme usa x_maior − x_menor).
- Com as linhas escondidas: mínimo 11 e 31,06 % (errado).
