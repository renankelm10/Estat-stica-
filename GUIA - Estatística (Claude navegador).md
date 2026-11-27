# GUIA — Estatística descritiva em planilha (para Claude no navegador)

> **Como usar:** crie um Projeto no claude.ai, cole este arquivo inteiro nas *instruções do projeto*
> (ou suba como arquivo de conhecimento) e envie a planilha nova + as questões.
> Validado em 7 blocos (Q03–Q50): **48/48 corretas no gabarito oficial**.
> Temas da P2 e **funções permitidas**: ver `05 - P2: temas e funções das aulas.md`.
> **Planilha da P2:** mapa e armadilhas em `06 - P2 planilha: mapa e armadilhas.md` — sempre `tabela[coluna]`; há 1.250 linhas e colunas L:P escondidas (fonte branca) fora das tabelas.

---

## 1. Regras de comportamento (obrigatórias)
1. **Nunca calcule de cabeça.** Abra a planilha com Python (ferramenta de análise/execução de código) e calcule tudo nela. Se não conseguir rodar código, diga isso antes de responder.
2. **Primeiro descubra a estrutura:** nomes das abas e colunas, nº de linhas, valores ausentes, unidades. Leia a aba de instruções/descrição se houver.
3. Para cada questão: **(a)** transcreva o enunciado, **(b)** traduza a linguagem leiga para o termo técnico (tabela §2), **(c)** marque as palavras-gatilho (§3), **(d)** calcule no Python, **(e)** dê a fórmula Excel pt-BR equivalente, **(f)** responda.
4. Em múltipla escolha, **confira cada número citado em cada alternativa** contra os seus cálculos e diga por que cada uma está errada.
5. Se houver ambiguidade real, dê a resposta principal (a das regras abaixo) e liste a interpretação alternativa com o valor dela.
6. Entregue no final uma tabela `Nº | Resposta | Fórmula Excel pt-BR | Observação`.
7. Arredonde só no final, no nº de casas pedido. Contagens esperadas → inteiro.

## 2. Tradução: linguagem do professor → termo estatístico ✅
| Frase no enunciado | Significa | Excel pt-BR |
|---|---|---|
| “valor médio” | média | `MÉDIA` |
| “quanto costuma se afastar do valor médio”, “oscilação típica”, “uma unidade de desvio-padrão” | desvio-padrão **amostral** | `DESVPAD.A` |
| “lembrando que os registros são uma amostra” | confirma n−1 | `DESVPAD.A` / `VAR.A` |
| “valor que aparece com maior frequência” | moda | `MODO.MULT` |
| “a no máximo k desvios-padrão (inclusivo), para mais ou para menos” | `|x − média| ≤ k·s` | `(CONT.SE(x;">="&m-k*s)-CONT.SE(x;">"&m+k*s))/CONT.VALORES(x)` |
| “pelo menos A e menos de B” | `x ≥ A` e `x < B` | `CONT.SE(x;">="&A)-CONT.SE(x;">="&B)` |
| “se seguissem exatamente a curva em formato de sino, com o valor médio e a oscilação típica da amostra” | normal(média, s amostral); esperado = P × n | `(DIST.NORM.N(B;m;s;VERDADEIRO)-DIST.NORM.N(A;m;s;VERDADEIRO))*n` |
| “indicador de achatamento”, “concentração no pico” | curtose **em excesso** (normal = 0) | `CURT` |
| “indicador de simetria/assimetria” | assimetria | `DISTORÇÃO` |
| “atípicas, fora dos limites usuais do diagrama de caixa (box plot)” | outliers: `< Q1−1,5·IQR` ou `> Q3+1,5·IQR` | `QUARTIL.INC` |
| “amplitude ocupada pelos 50% centrais” | IQR = Q3 − Q1 | |
| “IRQ/σ”, “IQR / oscilação típica” | razão IQR ÷ s | normal ≈ **1,349** |
| “critério de George & Mallery” | assimetria **e** curtose entre −2 e +2 → pode usar a normal | |
| “simétrica em torno da média, em formato de sino, com média μ e desvio-padrão σ” (sem planilha) | normal teórica com os parâmetros dados | `DIST.NORM.N(x;μ;σ;VERDADEIRO)` |
| “a quantos desvios-padrão, e em que sentido” | z = (x − μ)/σ, com sinal (acima/abaixo) | `PADRONIZAR(x;μ;σ)` |
| “chance de cair em uma dessas duas situações” (abaixo de a **ou** acima de b) | soma das duas caudas | `DIST.NORM.N(a;…)+1-DIST.NORM.N(b;…)` |
| “em quantas das n viagens/casos” | esperado = n × P → inteiro | `=n*P` |
| “os x% menores / maiores”, “abaixo de qual valor / valor mínimo” | normal inversa no percentil x ou 1 − x | `INV.NORM.N(p;μ;σ)` |
| “faixa central que reúne c%” | limites nos percentis (1 − c)/2 e (1 + c)/2 | `INV.NORM.N` |
| “partindo da média e subindo, quantos DP para reunir mais x%” | z no percentil 0,5 + x | `INV.NORMP.N(0,5+x)` |
| “por anos de controle, a oscilação típica é σ” + amostra de n com média x̄ | IC com σ conhecido (z) | `INT.CONFIANÇA.NORM(α;σ;n)` |
| “margem de erro, para mais ou para menos” | e = z·σ/√n | `INT.CONFIANÇA.NORM` |
| “menor média compatível com a estimativa” | x̄ − e | `=média-erro` |
| “quantos precisam responder”, “erro máximo de e” (σ conhecido) | n = z²·σ²/e², para cima | `=ARREDONDAR.PARA.CIMA((z*σ/e)^2;0)` |
| “custa R$ c cada, orçamento R$ B, menor erro possível” | n = B/c → erro | `=INT.CONFIANÇA.NORM(α;σ;B/c)` |
| “sem histórico”, “amostra-piloto” (só s da amostra) | t de Student, gl = n − 1 | `INV.T.BC(α;gl)`, `INT.CONFIANÇA.T(α;s;n)` |
| “valor da distribuição adequada que delimita a faixa central” | t (σ desconhecido) ou z (σ conhecido) | `INV.T.BC` / `ABS(INV.NORMP.N(α/2))` |
| “quantos precisam ser pesados” mantendo s da piloto (σ desconhecido) | iterar n = t²s²/e² (gl = n − 1) até estabilizar | `=ARREDONDAR.PARA.CIMA((INV.T.BC(α;n-1)*s/e)^2;0)` |
| “x de n aprovaram”, “percentual que aprova” | proporção p = x/n; erro = z·√(pq/n) | `INT.CONFIANÇA.NORM(α;RAIZ(p*q);n)` |
| “se proteger no pior caso possível” | p = q = 0,5 | `=ARREDONDAR.PARA.CIMA((z/e)^2*0,5*0,5;0)` |
| “a mais fora do padrão em relação à própria linha/grupo” | maior escore z (cada um com sua média e DP) | `PADRONIZAR` de cada um |

✅ = validado no gabarito oficial (inclusive as 4 linhas da normal teórica, Q13–Q20).

## 3. Pegadinhas confirmadas ✅
- **Amostra → n−1.** Use `DESVPAD.A`, salvo se disser “população”.
- **“Inclusivo” → ≤**; “pelo menos” → ≥; “menos de” → <; “mais de” → >; “no máximo” → ≤.
- **Curtose do Excel (`CURT`) é em excesso**: normal = 0. Foi a definição aceita (2,32 → passa do limite 2).
- **Outliers com `QUARTIL.INC`** (= quantil linear do pandas, padrão). Se `QUARTIL.EXC` der contagem diferente, avise.
- **Contagem esperada pela normal** → arredondar para inteiro (1.386,4 → 1.386).
- **Questão de síntese reaproveita as anteriores**: a múltipla escolha final usa a curtose, a assimetria, IQR/σ, outliers e média/mediana/moda já calculados. As alternativas erradas costumam:
  - trocar o sinal da curtose (“achatada, abaixo de −2” quando na verdade é +2,32, pico alto);
  - culpar o indicador que está OK (ex.: assimetria pequena);
  - afirmar “média, mediana e moda coincidem” (verifique: moda costuma diferir);
  - inventar um limite falso (“mais de 5% fora do box plot” quando são 3%).
- **Leitura combinada** (útil para justificar): % em ±1 DP acima de 68,3%, curtose > 0 e IQR/σ < 1,349 indicam o mesmo: **pico alto + caudas pesadas** (leptocúrtica).

## 4. Roteiro típico do questionário (sequência observada)
Para **uma variável** de cada vez:
1. média → 2. DP amostral → 3. moda → 4. % em média ± 1 DP (inclusivo) → 5. contagem numa faixa [A; B) →
6. contagem esperada na mesma faixa pela normal → 7. curtose → 8. nº de outliers do box plot → 9. IQR/σ →
10. múltipla escolha: George & Mallery (pode usar a normal?).
Espere o mesmo roteiro com **outra variável/outros números**. As questões 1–2 (não vistas ainda) provavelmente são n, mínimo/máximo ou contagens.

## 5. Script pronto (rodar no Python do Claude)
Troque `ARQ`, `ABA`, `COL` e a faixa `A`, `B`.

```python
import pandas as pd, numpy as np
from scipy.stats import norm

ARQ = "planilha.xlsx"   # nome do arquivo enviado
ABA = None              # None = descobrir; senão o nome da aba de dados
COL = "Massa (g)"       # variável da questão
A, B = 190, 210         # faixa "pelo menos A e menos de B"

if ABA is None:
    xl = pd.ExcelFile(ARQ); print(xl.sheet_names)
    ABA = max(xl.sheet_names, key=lambda s: len(pd.read_excel(ARQ, s)))
df = pd.read_excel(ARQ, sheet_name=ABA)
print(df.shape); print(df.dtypes); print(df.isna().sum())

x = df[COL].dropna(); n = len(x)
m, s, sp = x.mean(), x.std(ddof=1), x.std(ddof=0)
q1, q3 = x.quantile(.25), x.quantile(.75)              # = QUARTIL.INC
q1e, q3e = np.percentile(x, 25, method="weibull"), np.percentile(x, 75, method="weibull")  # = QUARTIL.EXC
iqr = q3 - q1; lo, hi = q1 - 1.5*iqr, q3 + 1.5*iqr
vc = x.value_counts(); modas = vc[vc == vc.max()].index.tolist()
moda_excel = next(v for v in x if v in modas)          # moda (MODO.MULT lista todas; se empatar, ver “empate de modas”)
dentro = ((x - m).abs() <= s).sum()
faixa = ((x >= A) & (x < B)).sum()
p = norm.cdf(B, m, s) - norm.cdf(A, m, s)
skew, kurt = x.skew(), x.kurt()                        # = DISTORÇÃO, CURT (excesso)
out = ((x < lo) | (x > hi)).sum()

r = {
 "n": n, "média": m, "mediana": x.median(), "DP amostral (DESVPAD.A)": s, "DP populacional": sp,
 "moda (MODO.MULT)": moda_excel, "freq. da moda": vc.max(), "empate de modas": modas if len(modas) > 1 else "não",
 "mín": x.min(), "máx": x.max(), "Q1 INC": q1, "Q3 INC": q3, "Q1 EXC": q1e, "Q3 EXC": q3e, "IQR": iqr,
 "% em ±1 DP (≤)": dentro / n * 100, "qtd em ±1 DP": dentro,
 f"qtd em [{A};{B})": faixa, "esperado normal": p * n, "esperado normal (inteiro)": round(p * n),
 "assimetria": skew, "curtose excesso": kurt, "curtose não-excesso": kurt + 3,
 "lim. inferior": lo, "lim. superior": hi, "outliers": out, "outliers abaixo": (x < lo).sum(),
 "outliers acima": (x > hi).sum(), "% outliers": out / n * 100,
 "IQR/σ": iqr / s, "IQR/σ normal": 1.349,
 "George&Mallery ok?": abs(skew) <= 2 and abs(kurt) <= 2,
}
for k, v in r.items(): print(f"{k:28s} {v}")
```

## 6. Fórmulas Excel pt-BR de referência (separador `;`)
**Use só funções vistas nas aulas** (ver `05 - P2: temas e funções das aulas.md`): ex. `MODO.MULT` (não MODO.ÚNICO),
`CONT.SE`/`CONT.VALORES` (não CONT.SES/CONT.NÚM), `INV.NORMP.N`, `DISTR.BINOM`, `DIST.POISSON`, `DISTR.EXPON`,
`FATORIAL`, `PERMUT`, `PERMUTAS`, `COMBIN`, `COMBINA`, `MULTINOMIAL`, `INT.CONFIANÇA.NORM`/`.T`, `INV.T.BC`.

**Padrão de entrega:** no Excel, só duas colunas: A = `3-`, B = resposta com a fórmula (sem cabeçalho, cores ou auxiliares).
Coluna sempre como `tabela[coluna]` (ex.: `=MÉDIA(tbPomar[Massa (g)])`); fórmula curta, pode apontar para outra resposta; sem `ARRED`.
Múltipla escolha/discursiva: **sem texto na célula**, só a fórmula do número que justifica a resposta.
Conta com quadrado: agrupar e elevar uma vez só, `=ARREDONDAR.PARA.CIMA((z*σ/e)^2;0)`.

| Medida | Fórmula (x = `tbPomar[Coluna]`) |
|---|---|
| média / mediana / moda | `=MÉDIA(x)` / `=MED(x)` / `=MODO.MULT(x)` |
| DP amostral | `=DESVPAD.A(x)` |
| % em ±1 DP (inclusivo) | `=(CONT.SE(x;">="&B1-B2)-CONT.SE(x;">"&B1+B2))/CONT.VALORES(x)` (B1 = média, B2 = DP) |
| contagem [A;B) | `=CONT.SE(x;">="&A)-CONT.SE(x;">="&B)` |
| esperado normal | `=(DIST.NORM.N(B;B1;B2;VERDADEIRO)-DIST.NORM.N(A;B1;B2;VERDADEIRO))*CONT.VALORES(x)` |
| curtose / assimetria | `=CURT(x)` / `=DISTORÇÃO(x)` |
| outliers | `=CONT.SE(x;"<"&Q1-1,5*(Q3-Q1))+CONT.SE(x;">"&Q3+1,5*(Q3-Q1))` com `Q1=QUARTIL.INC(x;1)` |
| IQR/σ | `=(QUARTIL.INC(x;3)-QUARTIL.INC(x;1))/DESVPAD.A(x)` |
| George & Mallery | só o número: `=CURT(x)` (e `=DISTORÇÃO(x)`), comparar com ±2 |
| grupo (matricial) | `{=MÉDIA(SE(grupo="Nome";x))}`, `{=DESVPAD.A(SE(grupo="Nome";x))}`, `{=SOMA((grupo="Nome")*(x>=lim))}` |
| normal, erro, tamanho de amostra | ver `03 - Formulário.md` |

## 7. Exemplo resolvido (1º questionário, Massa dos frutos, n = 5.000) ✅
| Nº | Pergunta | Resposta |
|---|---|---|
| 3 | média | 183,60 g |
| 4 | DP (amostra) | 20,74 g |
| 5 | moda | 187,7 g |
| 6 | % em ±1 DP | 73,80 % |
| 7 | qtd ≥190 e <210 | 1.348 |
| 8 | esperado normal na faixa | 1.386 |
| 9 | curtose | 2,32 |
| 10 | outliers box plot | 158 |
| 11 | IQR/σ | 1,1667 |
| 12 | George & Mallery | alternativa 5: não deve usar (curtose 2,32 > 2) |

## 8. Histórico de validação
| Questionário | Resultado | Lições novas |
|---|---|---|
| 1 — Pomar/Massa | 10/10 ✅ | todas as regras das §2–§3 confirmadas |
| 2 — Ônibus Intercamp (normal teórica, Q13–Q20) | 8/8 ✅ | μ = 32, σ = 6: 12,17 % · +1,67 · 4,78 % · 58,89 % · 24,75 % · 13,90 % · 14 viagens · Q20 alternativa 1 (z 1,75 × 1,50) |
| 3 — Acidez Hamlin (histórica N(0,88; 0,12) × amostra, Q21–Q28) | 8/8 ✅ | 0,7262 · −1,2816 · 1,0044 · 0,5709 · 1,2816 · 12,93 % · 0,9807 · alternativa 3 |
| 4 — Arroz, erro de amostragem com σ conhecido (Q29–Q34) | 6/6 ✅ | 1,96 · ±7,89 · 204,11 · ±3,94 · ±6,62 · alternativa 6 |
| 5 — Estágios, tamanho de amostra (Q35–Q39) | 5/5 ✅ | 1,96 · 189 · 753 · 133 · ±1,74 |
| 6 — Cookies, t de Student (Q40–Q45) | 6/6 ✅ | 4,47 · 2,9768 · ±3,44 · 37,36 · 63 · alternativa 4 |
| 7 — Biblioteca, proporção (Q46–Q50) | 5/5 ✅ | ±4,80 p.p. · 60,20 % · 972 · 1.068 · 1.844 |
