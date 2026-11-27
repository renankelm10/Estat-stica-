# 05 — P2: temas e funções do Excel vistas nas aulas

> **Regra:** só entregar fórmulas com funções desta lista. Se a resposta der o mesmo número com outra função,
> trocar pela função da aula. Lista extraída dos slides das Aulas 09 a 14 (prof. Carlos E. Farias).

## Temas da P2
| Questão | Tema | Subquestões | Nota |
|---|---|---|---|
| Q01 | permutação, arranjo **ou** combinação **simples** (teórico e prático) | 6 | 1,8 |
| Q02 | permutação, arranjo **ou** combinação **com repetição** (teórico e prático) | 6 | 1,8 |
| Q03 | distribuição **binomial ou Poisson** (teórico e prático) | 6 | 1,8 |
| Q04 | distribuição **uniforme ou exponencial** (teórico e prático) | 6 | 1,8 |
| Q05 | distribuição **normal e erro de amostragem** (teórico e prático) | 10 | 2,8 |

## Funções por aula
| Aula | Tema | Funções (pt-BR) |
|---|---|---|
| 09 | Análise combinatória | `FATORIAL`, `MULTINOMIAL`, `PERMUT`, `PERMUTAS`, `COMBIN`, `COMBINA` |
| 10 | Probabilidade (contagem prática em tabela) | `FATORIAL`, `MULTINOMIAL`, `PERMUT`, `PERMUTAS`, `COMBIN`, `COMBINA`, `CONT.SE`, `CONT.VALORES`, `FILTRO`, `ÚNICO`, `LINS`, `PARACOL`, `UNIRTEXTO`, `LET`, `SE`, `SOMA` |
| 11 | Esperança, risco, binomial | `SOMARPRODUTO` (esperança), `RAIZ` (σ manual), `DISTR.BINOM`, `SEQUÊNCIA` |
| 12 | Poisson, uniforme, exponencial | `DIST.POISSON`, `DISTR.EXPON` (uniforme: **sem função**, fórmula manual) |
| 13 | Normal | `MÉDIA`, `MED`, `MODO.MULT`, `DESVPAD.A`, `DESVPAD.P`, `CURT`, `DISTORÇÃO`, quartis (`QUARTIL.INC`/`.EXC`, “do 1º bim”), `DIST.NORM.N`, `PADRONIZAR`, `DIST.NORMP.N`, `INV.NORM.N`, `INV.NORMP.N` |
| 14 | Dimensionamento de amostra / erro | `DESVPAD.A`, `DESVPAD.P`, `VAR.A`, `VAR.P`, `ABS`, `INV.NORMP.N`, `INT.CONFIANÇA.NORM`, `INV.T.BC`, `INV.T`, `INT.CONFIANÇA.T`, `ARREDONDAR.PARA.CIMA` |

## Como cada tema é escrito nos slides
| Caso | Fórmula da aula |
|---|---|
| Permutação simples | `=FATORIAL(n)` (até 170) |
| Permutação com repetição | `=MULTINOMIAL(n1;n2;…)` (só as contagens; o Excel soma o n) |
| Arranjo simples | `=PERMUT(n;k)` |
| Arranjo com repetição | `=PERMUTAS(n;k)` (= nᵏ) |
| Combinação simples | `=COMBIN(n;k)` |
| Combinação com repetição | `=COMBINA(n;k)` |
| Esperança | `=SOMARPRODUTO(valores;probabilidades)` |
| Binomial exatamente k | `=DISTR.BINOM(k;n;p;FALSO)` |
| Binomial no máximo k / menos de k | `=DISTR.BINOM(k;n;p;VERDADEIRO)` / `=DISTR.BINOM(k-1;n;p;VERDADEIRO)` |
| Binomial no mínimo k / mais de k | `=1-DISTR.BINOM(k-1;n;p;VERDADEIRO)` / `=1-DISTR.BINOM(k;n;p;VERDADEIRO)` |
| Poisson | `=DIST.POISSON(k;λ;FALSO/VERDADEIRO)` (mesma lógica da binomial) |
| Exponencial P(T ≤ t) | `=DISTR.EXPON(t;λ;VERDADEIRO)` (λ = 1/média); FALSO só para o gráfico f(t) |
| Uniforme contínua | manual: `=(b-a)…`, `=(x-a)/(b-a)` |
| Normal P(X ≤ x) | `=DIST.NORM.N(x;μ;σ;VERDADEIRO)`; acima: `=1-…` |
| z / tabela Z | `=PADRONIZAR(x;μ;σ)` / `=DIST.NORMP.N(z;VERDADEIRO)` (tabela a partir da média: `-0,5`) |
| Normal inversa | `=INV.NORM.N(p;μ;σ)` (valor) / `=INV.NORMP.N(p)` (z) |
| z de confiança | `=ABS(INV.NORMP.N(α/2))` |
| Erro com σ conhecido | `=INT.CONFIANÇA.NORM(α;σ;n)` |
| Erro com s da amostra | `=INT.CONFIANÇA.T(α;s;n)`; t: `=INV.T.BC(α;n-1)` |
| Unicaudal | `=INV.T(1-α;gl)` e `=INT.CONFIANÇA.T(2*α;s;n)` |
| Tamanho de amostra | sem função: `n = z²·σ²/e²` ou `z²·p·q/e²` → `=ARREDONDAR.PARA.CIMA(n;0)`; população finita: fator `√((N−n)/(N−1))` manual |

## ⚠️ Nome certo da função (pt-BR × nome interno)
Ao gravar por script, usar a versão **nova** (com `_xlfn.`), senão o Excel mostra o nome antigo sem ponto:
| Aula (pt-BR) | Interno correto | Errado (legado → aparece como) |
|---|---|---|
| `DISTR.BINOM` | `_xlfn.BINOM.DIST` | `BINOMDIST` → DISTRBINOM |
| `DIST.POISSON` | `_xlfn.POISSON.DIST` | `POISSON` → POISSON |
| `DISTR.EXPON` | `_xlfn.EXPON.DIST` | `EXPONDIST` → DISTEXPON |
| `DIST.NORM.N` / `INV.NORM.N` | `_xlfn.NORM.DIST` / `_xlfn.NORM.INV` | `NORMDIST` → DIST.NORM |
| `INV.NORMP.N` / `DIST.NORMP.N` | `_xlfn.NORM.S.INV` / `_xlfn.NORM.S.DIST` | `NORMSINV` → INV.NORMP |
| `PERMUTAS` / `COMBINA` | `_xlfn.PERMUTATIONA` / `_xlfn.COMBINA` | — |
| `INT.CONFIANÇA.NORM` / `.T` | `_xlfn.CONFIDENCE.NORM` / `_xlfn.CONFIDENCE.T` | `CONFIDENCE` → INT.CONFIANÇA |
| `INV.T.BC` | `_xlfn.T.INV.2T` | `TINV` → INVT |

## Trocas feitas no Gabarito (mesmo resultado, função da aula)
| Nº | Antes | Agora |
|---|---|---|
| 5 | `MODO.ÚNICO` | `MODO.MULT` |
| 6, 7 | `CONT.SES` | diferença de `CONT.SE` |
| 6, 8 | `CONT.NÚM` | `CONT.VALORES` |
| 25 | `INV.NORMP.N` escrito errado como “INV.NORM.P” | `INV.NORMP.N` |
| 26 | `CONT.SES` | `SOMA((Variedade="Hamlin")*(Acidez>=B21))/CONT.SE(...)` (matricial) |
| 27 | `MÉDIASES` | `MÉDIA(SE(...))` (matricial) |
