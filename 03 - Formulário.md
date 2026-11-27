# 03 — Formulário (Excel pt-BR ↔ estatística)

## ✍️ Padrão de escrita das fórmulas (pedido do usuário)
1. **Coluna = tabela[coluna]**: `=MÉDIA(tbPomar[Massa (g)])`, nunca `Pomar!H2:H5001`.
2. **Fórmulas curtas**: uma função por fórmula sempre que possível. Conta grande vira linhas auxiliares
   (Q1, Q3, IQR, limites…) e a fórmula seguinte aponta para a célula (`=C15/C5`).
3. Preferir `CONT.SES` com limites em células a `SOMARPRODUTO(--(ABS(...)))`.
4. Sem `ARRED`: arredondar pelo formato da célula.
5. Normal com média/DP dados no enunciado: números direto na fórmula, `=DIST.NORM.N(25;32;6;VERDADEIRO)`.
6. A aba `Gabarito` é gerada por `scripts/gabarito_simples.py` (fórmulas escritas em pt-BR, o script traduz).

> Referência rápida. Intervalos usam a tabela `tbPomar` ou o intervalo fixo da aba `Pomar` (linhas 2 a 5001).
> Separador de argumentos no Excel pt-BR: `;`.

| Letra | Coluna | Intervalo fixo |
|---|---|---|
| B | Data | `Pomar!$B$2:$B$5001` |
| C | Variedade | `Pomar!$C$2:$C$5001` |
| D | Altura (m) | `Pomar!$D$2:$D$5001` |
| E | Copa (m) | `Pomar!$E$2:$E$5001` |
| F | Tronco (cm) | `Pomar!$F$2:$F$5001` |
| G | Frutos | `Pomar!$G$2:$G$5001` |
| H | Massa (g) | `Pomar!$H$2:$H$5001` |
| I | Brix (°Bx) | `Pomar!$I$2:$I$5001` |
| J | Acidez (%) | `Pomar!$J$2:$J$5001` |
| K | Suco (%) | `Pomar!$K$2:$K$5001` |

## Tendência central e dispersão
| Medida | Excel pt-BR | Observação |
|---|---|---|
| Média | `=MÉDIA(Pomar!I2:I5001)` | |
| Mediana | `=MED(Pomar!I2:I5001)` | |
| Moda | `=MODO.ÚNICO(...)` / `=MODO.MULT(...)` | contínuas raramente têm moda útil |
| DP amostral | `=DESVPAD.A(...)` | **padrão aqui** (amostra) |
| DP populacional | `=DESVPAD.P(...)` | só se pedir “população” |
| Variância amostral | `=VAR.A(...)` | |
| Coef. de variação | `=DESVPAD.A(x)/MÉDIA(x)` | em % ×100 |
| Amplitude | `=MÁXIMO(x)-MÍNIMO(x)` | |
| Quartis | `=QUARTIL.INC(x;1)` | comparar com `QUARTIL.EXC` |
| Percentil | `=PERCENTIL.INC(x;0,9)` | |
| AIQ (IQR) | `=QUARTIL.INC(x;3)-QUARTIL.INC(x;1)` | outliers: < Q1−1,5·AIQ ou > Q3+1,5·AIQ |
| Assimetria | `=DISTORÇÃO(x)` | |
| Curtose | `=CURT(x)` | |
| Escore z | `=(valor-MÉDIA(x))/DESVPAD.A(x)` | |

## Condicionais
| Objetivo | Excel pt-BR |
|---|---|
| Contar variedade | `=CONT.SE(Pomar!C2:C5001;"Pera")` |
| Contar com 2 critérios | `=CONT.SES(Pomar!C2:C5001;"Pera";Pomar!I2:I5001;">=12")` |
| Média condicional | `=MÉDIASES(Pomar!I2:I5001;Pomar!C2:C5001;"Valência")` |
| Soma condicional | `=SOMASES(...)` |
| Filtro por mês | `=CONT.SES(Pomar!B2:B5001;">="&DATA(2026;5;1);Pomar!B2:B5001;"<"&DATA(2026;6;1))` |
| DP condicional (matricial) | `=DESVPAD.A(FILTRO(Pomar!I2:I5001;Pomar!C2:C5001="Natal"))` |
| Mediana condicional | `=MED(FILTRO(...))` |
| Proporção | `=CONT.SES(...)/CONT.VALORES(Pomar!C2:C5001)` |

## Derivadas úteis
| Grandeza | Excel pt-BR |
|---|---|
| Massa total colhida por árvore (kg) | `=G2*H2/1000` |
| Suco por árvore (kg) | `=G2*H2*K2/100/1000` |
| Massa média por fruto ponderada | `=SOMARPRODUTO(G2:G5001;H2:H5001)/SOMA(G2:G5001)` |
| Ratio (Brix/Acidez) | `=I2/J2` (índice de maturação) |

## Relação entre variáveis / inferência
| Medida | Excel pt-BR |
|---|---|
| Correlação de Pearson | `=CORREL(x;y)` |
| Covariância amostral | `=COVARIAÇÃO.S(x;y)` |
| Inclinação / intercepto | `=INCLINAÇÃO(y;x)` / `=INTERCEPÇÃO(y;x)` |
| R² | `=RQUAD(y;x)` |
| Erro padrão da média | `=DESVPAD.A(x)/RAIZ(CONT.NÚM(x))` |
| IC 95% (t) margem | `=INT.CONFIANÇA.T(0,05;DESVPAD.A(x);CONT.NÚM(x))` |
| IC 95% (z) margem | `=INT.CONFIANÇA.NORM(0,05;DESVPAD.A(x);CONT.NÚM(x))` |
| Probabilidade normal | `=DIST.NORM.N(x;média;dp;VERDADEIRO)` |

## Fórmulas confirmadas em questões
Troque `H` pela coluna da variável (intervalo `Pomar!$H$2:$H$5001`).
| Questão | Fórmula pt-BR |
|---|---|
| Q03 média | `=MÉDIA(H)` |
| Q04 DP amostral | `=DESVPAD.A(H)` |
| Q05 moda | `=MODO.ÚNICO(H)` |
| Q06 % em ±1 DP | `=SOMARPRODUTO(--(ABS(H-MÉDIA(H))<=DESVPAD.A(H)))/CONT.NÚM(H)` |
| Q07 contagem em [a; b) | `=CONT.SES(H;">="&a;H;"<"&b)` |
| Q08 esperado normal em [a; b) | `=(DIST.NORM.N(b;MÉDIA(H);DESVPAD.A(H);VERDADEIRO)-DIST.NORM.N(a;MÉDIA(H);DESVPAD.A(H);VERDADEIRO))*CONT.NÚM(H)` |
| Q09 curtose | `=CURT(H)` |
| Q10 outliers | `=SOMARPRODUTO((H<Q1-1,5*(Q3-Q1))+(H>Q3+1,5*(Q3-Q1)))` |
| Q11 IQR/DP | `=(QUARTIL.INC(H;3)-QUARTIL.INC(H;1))/DESVPAD.A(H)` |

> Versão simples usada na aba Gabarito (com `M = tbPomar[Massa (g)]` e células auxiliares):
> Q6 `=CONT.SES(M;">="&C7;M;"<="&C8)/C3` · Q8 `=C10*C3` · Q10 `=CONT.SE(M;"<"&C17)+CONT.SE(M;">"&C18)` · Q11 `=C16/C5`.

## Normal teórica (μ e σ dados no enunciado) [Q13–Q19]
| Pedido | Excel pt-BR |
|---|---|
| P(X ≤ a) | `=DIST.NORM.N(a;μ;σ;VERDADEIRO)` |
| P(X > a) | `=1-DIST.NORM.N(a;μ;σ;VERDADEIRO)` |
| P(a < X < b) | `=DIST.NORM.N(b;μ;σ;VERDADEIRO)-DIST.NORM.N(a;μ;σ;VERDADEIRO)` |
| P(X < a) + P(X > b) | `=DIST.NORM.N(a;μ;σ;VERDADEIRO)+1-DIST.NORM.N(b;μ;σ;VERDADEIRO)` |
| escore z | `=PADRONIZAR(x;μ;σ)` |
| esperado em n casos | `=n*P` → arredondar para inteiro |
| valor para uma probabilidade | `=INV.NORM.N(p;μ;σ)` |
| comparar dois grupos [Q20] | `=PADRONIZAR(x1;μ1;σ1)` × `=PADRONIZAR(x2;μ2;σ2)` → maior z = mais fora do padrão |

> Ao gravar via openpyxl, as funções novas precisam do prefixo `_xlfn.` (`_xlfn.STDEV.S`, `_xlfn.MODE.SNGL`, `_xlfn.NORM.DIST`, `_xlfn.QUARTILE.INC`). Sem ele, o Excel mostra `#NOME?`.
