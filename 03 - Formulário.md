# 03 — Formulário (Excel pt-BR ↔ estatística)

> Separador de argumentos no Excel pt-BR: `;`. **Só funções vistas nas aulas** (lista completa em
> `05 - P2: temas e funções das aulas.md`). `M` abaixo = `tbPomar[Massa (g)]` (ou a coluna da questão).

## ✍️ Padrão de entrega no Excel (pedido do usuário)
1. Aba `Gabarito` **o mais básica possível**: coluna A = `3-`, `4-`…; coluna B = resposta com a fórmula na célula.
   Sem cabeçalho, cores, explicações, linhas auxiliares ou linhas alternativas.
2. **Coluna = tabela[coluna]**: `=MÉDIA(tbPomar[Massa (g)])`, nunca `Pomar!H2:H5001`.
3. Fórmula curta; pode apontar para outra resposta (ex.: `B1` = média, `B2` = DP).
4. Sem `ARRED`: só o formato da célula (% nas probabilidades). Exceção: tamanho de amostra → `ARREDONDAR.PARA.CIMA`.
4b. **Conta com quadrado: agrupar e elevar uma vez só.** n = `(z*σ/e)^2`, nunca `z^2*σ^2/e^2`.
    Ex.: Q36 `=ARREDONDAR.PARA.CIMA((B33*14/2)^2;0)` · Q44 `=ARREDONDAR.PARA.CIMA((INV.T.BC(0,01;62)*B38/1,5)^2;0)`.
5. **Múltipla escolha/discursiva: sem texto.** Só a fórmula do número que justifica a resposta
   (Q12 `=CURT(M)` → 2,32; Q20 `=PADRONIZAR(31;24;4)` → 1,75; Q28 `=B24` → 12,93 %; Q34 `=B29` → 204,11; Q45 `=B42` → 63).
6. Parâmetros dados no enunciado (μ, σ, n, α): números direto na fórmula, `=DIST.NORM.N(25;32;6;VERDADEIRO)`.
7. Dados listados no enunciado → aba própria com tabela (ex.: aba `Cookies`, `tbCookies[Massa (g)]`), criada pelo script.
8. Gerar com `python scripts/gabarito_simples.py` e **recalcular no LibreOffice** para gravar os valores
   (senão visualizadores mostram a célula vazia), copiando o arquivo de volta:
   `soffice --headless --calc --convert-to xlsx:"Calc MS Excel 2007 XML" --outdir /tmp/out pomar_alunos.xlsx`.

## Descritiva e forma (Aula 13 + 1º bim)
| Medida | Excel pt-BR |
|---|---|
| média / mediana | `=MÉDIA(M)` / `=MED(M)` |
| moda | `=MODO.MULT(M)` |
| DP amostral / populacional | `=DESVPAD.A(M)` / `=DESVPAD.P(M)` |
| variância amostral / populacional | `=VAR.A(M)` / `=VAR.P(M)` |
| n | `=CONT.VALORES(M)` |
| curtose (em excesso, normal = 0) / assimetria | `=CURT(M)` / `=DISTORÇÃO(M)` |
| quartis | `=QUARTIL.INC(M;1)` (ou `.EXC` se o enunciado pedir exclusivo) |
| IQR | `=QUARTIL.INC(M;3)-QUARTIL.INC(M;1)` |
| % em média ± 1 DP (inclusivo) | `=(CONT.SE(M;">="&B1-B2)-CONT.SE(M;">"&B1+B2))/CONT.VALORES(M)` |
| contagem em [a; b) | `=CONT.SE(M;">="&a)-CONT.SE(M;">="&b)` |
| outliers (1,5·IQR) | `=CONT.SE(M;"<"&Q1-1,5*IQR)+CONT.SE(M;">"&Q3+1,5*IQR)` com `QUARTIL.INC` |
| contagem com 2 condições | `{=SOMA((tbPomar[Variedade]="Hamlin")*(tbPomar[Acidez (%)]>=limite))}` (matricial) |
| média / DP de um grupo | `{=MÉDIA(SE(tbPomar[Variedade]="Hamlin";tbPomar[Acidez (%)]))}` / `{=DESVPAD.A(SE(…))}` |

## Normal (Aula 13)
| Pedido | Excel pt-BR |
|---|---|
| P(X ≤ a) | `=DIST.NORM.N(a;μ;σ;VERDADEIRO)` |
| P(X > a) | `=1-DIST.NORM.N(a;μ;σ;VERDADEIRO)` |
| P(a < X < b) | `=DIST.NORM.N(b;μ;σ;VERDADEIRO)-DIST.NORM.N(a;μ;σ;VERDADEIRO)` |
| P(X < a) + P(X > b) | `=DIST.NORM.N(a;μ;σ;VERDADEIRO)+1-DIST.NORM.N(b;μ;σ;VERDADEIRO)` |
| esperado em n casos | `=P*n` (arredondar para inteiro na leitura) |
| escore z | `=PADRONIZAR(x;μ;σ)` |
| tabela Z (acumulada / a partir da média) | `=DIST.NORMP.N(z;VERDADEIRO)` / `…-0,5` |
| valor para uma probabilidade | `=INV.NORM.N(p;μ;σ)` |
| z para uma probabilidade | `=INV.NORMP.N(p)` |
| x% menores / x% maiores / faixa central c% | `p = x` / `p = 1-x` / limite inferior `p = (1-c)/2` |
| partindo da média, reunir mais x% | `=INV.NORMP.N(0,5+x)` |
| comparar dois grupos | `=PADRONIZAR(x1;μ1;σ1)` × `=PADRONIZAR(x2;μ2;σ2)` → maior z = mais fora do padrão |

## Erro de amostragem e tamanho de amostra (Aula 14)
| Pedido | σ conhecido (z) | σ desconhecido (t, gl = n − 1) |
|---|---|---|
| valor que delimita a faixa central | `=ABS(INV.NORMP.N(α/2))` | `=INV.T.BC(α;n-1)` |
| margem de erro | `=INT.CONFIANÇA.NORM(α;σ;n)` | `=INT.CONFIANÇA.T(α;s;n)` |
| menor / maior média compatível | `=média-erro` / `=média+erro` | idem |
| n para erro máximo e | `=ARREDONDAR.PARA.CIMA((z*σ/e)^2;0)` | iterar até estabilizar: `=ARREDONDAR.PARA.CIMA((INV.T.BC(α;gl)*s/e)^2;0)` |
| orçamento B, custo c por unidade | n = `B/c` → `=INT.CONFIANÇA.NORM(α;σ;B/c)` | `=INT.CONFIANÇA.T(α;s;B/c)` |
| proporção: margem de erro | `=INT.CONFIANÇA.NORM(α;RAIZ(p*q);n)` | — |
| proporção: n para erro e | `=ARREDONDAR.PARA.CIMA((ABS(INV.NORMP.N(α/2))/e)^2*p*q;0)`; pior caso p = q = 0,5 | — |
| unicaudal (limite) | — | `=INV.T(1-α;gl)` e `=INT.CONFIANÇA.T(2*α;s;n)` |

## Combinatória e outras distribuições (Aulas 09–12)
Ver tabela “Como cada tema é escrito nos slides” em `05 - P2: temas e funções das aulas.md`
(`FATORIAL`, `MULTINOMIAL`, `PERMUT`, `PERMUTAS`, `COMBIN`, `COMBINA`, `DISTR.BINOM`, `DIST.POISSON`, `DISTR.EXPON`, uniforme manual).

## Gravação via openpyxl
O script escreve em pt-BR e traduz. Funções novas levam prefixo `_xlfn.` (ex.: `_xlfn.STDEV.S`, `_xlfn.NORM.DIST`,
`_xlfn.NORM.S.INV`, `_xlfn.CONFIDENCE.T`, `_xlfn.T.INV.2T`); sem ele o Excel mostra `#NOME?`.
Fórmulas matriciais (`{=…}`) são gravadas como `ArrayFormula`.
