# 03 — Formulário (Excel pt-BR ↔ estatística)

## ✍️ Padrão de entrega no Excel (pedido do usuário)
0. **Só funções vistas nas aulas** — lista em `05 - P2: temas e funções das aulas.md`.
1. Aba `Gabarito` **o mais básica possível**: coluna A = `3-`, `4-`…; coluna B = resposta com a fórmula na célula.
   Sem cabeçalho, cores, explicações ou linhas auxiliares.
2. **Coluna = tabela[coluna]**: `=MÉDIA(tbPomar[Massa (g)])`, nunca `Pomar!H2:H5001`.
3. Fórmula curta; pode apontar para outra resposta (`B1` = média, `B2` = DP).
4. Sem `ARRED`: só o formato da célula (% nas probabilidades).
5. **Questão de múltipla escolha/discursiva: sem texto.** A célula traz só a fórmula do número que justifica
   a resposta (Q12 `=CURT(...)` → 2,32; Q20 `=PADRONIZAR(31;24;4)` → 1,75; Q28 `=B24` → 12,93 %).
6. Normal com média/DP do enunciado: números direto, `=DIST.NORM.N(25;32;6;VERDADEIRO)`.
6b. Dados listados no enunciado → aba própria com tabela (ex.: aba `Cookies`, `tbCookies[Massa (g)]`), criada pelo script.
7. Gerar com `scripts/gabarito_simples.py` e **recalcular no LibreOffice** para gravar os valores
   (senão visualizadores mostram a célula vazia):
   `soffice --headless --calc --convert-to xlsx:"Calc MS Excel 2007 XML" --outdir /tmp/out pomar_alunos.xlsx` e copiar de volta.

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

> Como está na aba Gabarito (`M = tbPomar[Massa (g)]`, B1 = média, B2 = DP):
> Q6 `=CONT.SES(M;">="&B1-B2;M;"<="&B1+B2)/CONT.NÚM(M)` · Q8 `=(DIST.NORM.N(210;B1;B2;VERDADEIRO)-DIST.NORM.N(190;B1;B2;VERDADEIRO))*CONT.NÚM(M)` · Q11 `=(QUARTIL.INC(M;3)-QUARTIL.INC(M;1))/B2`.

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
| z para uma probabilidade | `=INV.NORMP.N(p)` |
| x% menores / x% maiores / faixa central c% | `p = x` / `p = 1-x` / limite inferior `p = (1-c)/2` |
| % de um grupo que atinge um limite [Q26] | `=CONT.SES(tbPomar[Variedade];"Hamlin";tbPomar[Acidez (%)];">="&B21)/CONT.SE(tbPomar[Variedade];"Hamlin")` |
| DP de um grupo [Q27] | `{=DESVPAD.A(SE(tbPomar[Variedade]="Hamlin";tbPomar[Acidez (%)]))}` (matricial; no 365 basta Enter) |
| comparar dois grupos [Q20] | `=PADRONIZAR(x1;μ1;σ1)` × `=PADRONIZAR(x2;μ2;σ2)` → maior z = mais fora do padrão |

> Ao gravar via openpyxl, as funções novas precisam do prefixo `_xlfn.` (`_xlfn.STDEV.S`, `_xlfn.MODE.SNGL`, `_xlfn.NORM.DIST`, `_xlfn.QUARTILE.INC`). Sem ele, o Excel mostra `#NOME?`.
