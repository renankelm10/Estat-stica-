# 01 — Dataset: Pomar experimental de laranjas

Arquivo: `pomar_alunos.xlsx`
- Aba **Instruções**: descrição do estudo e das colunas.
- Aba **Pomar**: dados, intervalo `A1:K5001`, formatado como tabela do Excel chamada **`tbPomar`** (permite `tbPomar[Brix (°Bx)]`).
- Aba **Gabarito**: respostas e fórmulas (criada por nós, no final do arquivo).

## Contexto do estudo
- **Amostra** de 5.000 laranjeiras sorteadas no pomar da fazenda-escola → é AMOSTRA, não população.
- Safra 2026, de **02/03/2026 a 30/10/2026** (março a outubro, 8 meses).
- Cada linha = uma árvore avaliada em um dia de coleta. Linhas em ordem de data.
- Medidas de fruto e suco feitas com os frutos da própria árvore naquele dia.

## Colunas
| Coluna (Excel) | Letra | Significado | Unidade / tipo |
|---|---|---|---|
| Amostra | A | nº sequencial do registro (ordem de data) | id — **não é variável estatística** |
| Data | B | dia da avaliação/colheita | data |
| Variedade | C | Pera, Valência, Natal, Hamlin | qualitativa nominal |
| Altura (m) | D | solo → topo da copa | m, contínua |
| Copa (m) | E | diâmetro da copa na linha de plantio | m, contínua |
| Tronco (cm) | F | diâmetro do tronco a 20 cm do solo | **cm** (atenção: diferente das outras medidas em m) |
| Frutos | G | nº de frutos colhidos da árvore | contagem, discreta |
| Massa (g) | H | massa **média de UM fruto** da árvore | g (calibre) |
| Brix (°Bx) | I | açúcar do suco (sólidos solúveis) | °Bx, maior = mais doce |
| Acidez (%) | J | % de ácido cítrico | %, maior = mais ácido |
| Suco (%) | K | rendimento de suco (% da massa que vira suco) | % |

## Números de referência (para conferência rápida)
- n = 5.000; **sem valores ausentes**; sem linhas duplicadas.
- Contagem por variedade: Pera 1.825 · Valência 1.330 · Natal 1.110 · Hamlin 735.
- Contagem por mês: mar 605 · abr 633 · mai 606 · jun 639 · jul 663 · ago 568 · set 655 · out 631.

| Variável | média | DP amostral | mín | Q1 | mediana | Q3 | máx | assimetria |
|---|---|---|---|---|---|---|---|---|
| Altura (m) | 3,874 | 0,4237 | 2,17 | 3,61 | 3,90 | 4,16 | 5,37 | −0,30 |
| Copa (m) | 3,318 | 0,4863 | 1,98 | 2,90 | 3,34 | 3,69 | 5,11 | 0,11 |
| Tronco (cm) | 14,530 | 2,2737 | 9,1 | 12,9 | 14,2 | 16,0 | 25,1 | 0,67 |
| Frutos | 427,40 | 86,319 | 140 | 367 | 421 | 483 | 747 | 0,35 |
| Massa (g) | 183,60 | 20,743 | 82,5 | 171,2 | 183,5 | 195,4 | 321,8 | 0,20 |
| Brix (°Bx) | 11,370 | 1,0623 | 6,5 | 10,7 | 11,4 | 12,1 | 14,5 | −0,44 |
| Acidez (%) | 0,9135 | 0,1418 | 0,588 | 0,809 | 0,8895 | 0,99325 | 1,654 | 0,85 |
| Suco (%) | 49,210 | 3,7638 | 35,1 | 46,7 | 49,2 | 51,9 | 60,5 | −0,13 |

> Quartis acima são do pandas (método linear = `QUARTIL.INC` do Excel). `QUARTIL.EXC` dá valores ligeiramente diferentes — **pegadinha possível**.

Médias por variedade:
| Variedade | Altura | Copa | Tronco | Frutos | Massa | Brix | Acidez | Suco |
|---|---|---|---|---|---|---|---|---|
| Hamlin | 3,687 | 3,268 | 13,959 | 387,40 | 173,51 | 10,704 | 0,837 | 47,62 |
| Natal | 3,839 | 3,273 | 14,114 | 431,34 | 179,73 | 11,384 | 0,926 | 48,93 |
| Pera | 3,921 | 3,294 | 14,716 | 448,18 | 186,00 | 11,378 | 0,918 | 49,54 |
| Valência | 3,943 | 3,416 | 14,936 | 417,70 | 189,11 | 11,715 | 0,939 | 49,88 |

Correlações entre as variáveis numéricas: todas fracas (|r| < 0,08).

## Armadilhas do próprio dado
- **“Pera”** = laranja-pera (variedade), não a fruta.
- **Valência** tem acento: em fórmulas, escrever `"Valência"` exatamente (com “ê”).
- **Tronco em cm**, Altura/Copa em m: cuidado ao comparar/combinar.
- **Massa** é a média de 1 fruto, não a massa total da árvore. Massa total da árvore = `Frutos × Massa (g)` (em g; ÷1000 para kg).
- **Suco (%)** e **Acidez (%)** estão em pontos percentuais (49,2 = 49,2%), não em proporção.
- Média “geral” de Massa por fruto, ponderada pelos frutos, ≠ média simples da coluna Massa → `SOMARPRODUTO(Frutos;Massa)/SOMA(Frutos)`.
- **Amostra** (coluna A) é só um id; não calcular estatística sobre ela.
- Acidez tem assimetria positiva forte (0,85) e Tronco também (0,67): média > mediana nelas.
