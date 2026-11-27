# 02 — Padrões e pegadinhas

> Atualizado a cada questão. Cada item cita a questão onde apareceu (ex.: `[Q03]`).
> Antes de responder uma questão nova, varra esta lista inteira.

## A. Pegadinhas previstas (antes da 1ª questão, ainda a confirmar)
- [ ] Desvio padrão/variância **amostral (n−1)** × **populacional (n)**: os dados são amostra → `DESVPAD.A`.
- [ ] `QUARTIL.INC` × `QUARTIL.EXC` (e `PERCENTIL.INC` × `.EXC`) dão resultados diferentes.
- [ ] “Mais de” (>) × “pelo menos / no mínimo” (≥) × “até” (≤).
- [ ] Média simples × média **ponderada** (ex.: massa média de fruto ponderada pelo nº de frutos).
- [ ] Percentual do total × percentual dentro de uma variedade.
- [ ] Unidades: Tronco em cm; Massa em g por fruto; % em pontos percentuais.
- [ ] Filtro de mês/data: intervalos fechados ou abertos (“de março a maio” inclui maio inteiro).
- [ ] Arredondar apenas no resultado final, nas casas pedidas.
- [ ] “Pera” é variedade de laranja.

## B. Padrões confirmados nas respostas
- **Blocos por variável** [Q03–Q11]: uma variável (Massa) passa por um roteiro fixo:
  média → DP → moda → % em ±1 DP → contagem em faixa → esperado pela normal → curtose → outliers do box plot → IQR/DP.
  Quando chegar outra variável, esperar o **mesmo roteiro** e reaproveitar as fórmulas de `questoes/Q03-Q11 Massa (g).md` trocando a coluna.
- **Linguagem leiga no lugar do termo técnico** [Q03–Q11]: “oscilação típica” = DP; “maior frequência” = moda;
  “achatamento/concentração no pico” = curtose; “50% centrais” = IQR; “curva em sino” = normal. Tabela completa na nota do bloco.
- **Comparação observado × teórico** [Q07 × Q08]: a mesma faixa é contada nos dados e depois estimada pela normal.

- **Questão de síntese com alternativas** [Q12]: depois das contas, vem uma questão de múltipla escolha que **reutiliza** os resultados anteriores (curtose Q09, IQR/σ Q11, outliers Q10, média/mediana/moda Q03/Q05) para decidir se “pode usar a curva normal” pelo critério de **George & Mallery** (assimetria e curtose entre −2 e +2).
  As alternativas erradas trocam: o sinal da curtose (“achatada, abaixo de −2”), culpam a assimetria (que está ok), dizem que média = mediana = moda, ou inventam “mais de 5% fora do box plot”. **Conferir cada número citado em cada alternativa.**

> ✅ **Resultado oficial do 1º questionário: Q03–Q12 TODAS CORRETAS** usando as respostas principais
> (DESVPAD.A, MODO.ÚNICO [hoje MODO.MULT, função da aula], ≤ inclusivo, ≥/<, normal com s amostral arredondada para inteiro, CURT em excesso,
> outliers com QUARTIL.INC e 1,5·IQR, razão IQR/s, George & Mallery ±2). As linhas alternativas (x.1, x.2) NÃO foram necessárias.

- **Normal teórica sem planilha** [Q13–Q19]: o enunciado dá μ e σ (“simétrica, em formato de sino”) e pede
  probabilidades: ≤ x, > x, entre a e b, z-score com sentido, soma de duas caudas e contagem esperada (P × n).
  Não há amostra: usar o σ dado. Software e tabela z (2 casas) diferem na 2ª casa do %. ✅ 8/8.

- **Comparar grupos com média/DP diferentes** [Q20]: usar o escore z de cada um na própria distribuição; maior z = mais fora do padrão = menor chance de superar. As alternativas erradas trocam rótulos e porcentagens entre os grupos. ✅

- **Normal inversa** [Q21–Q25]: dada a % do grupo, achar o valor (`INV.NORM.N`) ou o z (`INV.NORMP.N`).
  “x% menores” → p = x; “x% maiores” → p = 1 − x; “faixa central com c%” → p = (1 − c)/2 no limite inferior;
  “partindo da média, reunir mais x%” → p = 0,5 + x. ✅
- **Referência histórica × amostra** [Q26–Q28]: aplicar o limite histórico aos dados reais filtrados (% observado)
  e recalcular o limite com média/DESVPAD.A da amostra; a múltipla escolha final confere esses números. ✅

- **Erro de amostragem com σ conhecido** [Q29–Q34]: “por anos de controle, a oscilação típica é X” → z e `INT.CONFIANÇA.NORM(α;σ;n)`.
  Variações pedidas: z da confiança, margem, limite inferior (média − erro), novo n, nova confiança e
  múltipla escolha de interpretação do IC (intervalo é da média, não das unidades; 95% dos intervalos contêm μ). ✅

- **Tamanho de amostra com σ conhecido** [Q35–Q39]: “erro máximo de e, com c% de confiança” → `n = z²·σ²/e²`,
  sempre `ARREDONDAR.PARA.CIMA`. Variações: novo erro, nova confiança; orçamento ÷ custo unitário = n → erro pela `INT.CONFIANÇA.NORM`. ✅

- **Erro com σ desconhecido** [Q40–Q45]: “sem histórico”, “amostra-piloto” → s da amostra e **t** (gl = n − 1):
  `INV.T.BC(α;gl)`, `INT.CONFIANÇA.T(α;s;n)`. n com t → **iterar** n = t²s²/e² até estabilizar (com z subestima). Dados listados no enunciado → aba própria com tabela (`tbCookies`). ⏳

- **Proporção** [Q46–Q49]: “x de n aprovaram” → p = x/n; erro = `INT.CONFIANÇA.NORM(α;RAIZ(p*q);n)` (em p.p.);
  n = `(z/e)^2*p*q` para cima; “pior caso” / “sem usar o resultado anterior” → p = q = 0,5. ⏳

## C. Pegadinhas confirmadas (✅ = validada pelo gabarito oficial)
- **“Lembrando que é uma amostra”** [Q04] → `DESVPAD.A` (n−1). Na Massa, A e P só diferem na 4ª casa (20,7426 × 20,7405).
- **“no máximo 1 DP (inclusivo), para mais ou para menos”** [Q06] → `ABS(x−média) <= s` (≤, não <).
- **“pelo menos X e menos de Y”** [Q07, Q08] → `>= X` e `< Y`.
- **Curtose** [Q09]: o Excel `CURT` dá curtose **em excesso** (normal = 0). Se as alternativas tiverem um valor ≈ 3 a mais, é a outra definição.
- **Outliers** [Q10]: regra 1,5·IQR com `QUARTIL.INC`. Na Massa, INC = EXC (mesmo resultado); conferir nas outras variáveis, porque pode mudar.
- **“IRQ / símbolo”** [Q11] = IQR dividido pelo DP amostral (o símbolo é σ ou s), não só o IQR.

- **z-score com sentido** [Q14]: “a quantos DP e em que sentido” → valor + sinal (acima/abaixo). ✅
- **Duas situações excludentes** [Q18]: “cair em uma dessas duas” → somar as caudas (limites com z diferentes). ✅
- **Enunciado com erro de digitação** [Q17]: “entre a média de 36” → ler “entre a média e 36”; registrar a alternativa. ✅

## D. Estilo do professor / das alternativas
- Cada bloco tem um **texto-base** + questões numéricas abertas e termina com **uma múltipla escolha** de síntese
  (Q12, Q20, Q28, Q34, Q45) que reaproveita os números anteriores. As alternativas erradas invertem rótulos,
  trocam z por t (ou o contrário), esquecem o √n, invertem “maior/menor” ou interpretam mal o intervalo de confiança.
- Linguagem leiga: “oscilação típica” = desvio-padrão; “curva em formato de sino” = normal; “sem histórico” = σ desconhecido.
- Numeração contínua entre blocos (começou em 3; Q01–Q02 não foram enviadas).
- O enunciado costuma dizer se o quartil é inclusivo ou exclusivo; sem menção → `QUARTIL.INC`.
