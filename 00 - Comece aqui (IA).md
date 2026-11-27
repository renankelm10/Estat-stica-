# 00 — Comece aqui (IA)

> Prompt de inicialização para qualquer IA que for responder questões desta disciplina de Estatística.
> Leia este arquivo inteiro **antes** de responder qualquer questão.

## Quem você é aqui
Você é um assistente que resolve as atividades de Estatística baseadas na planilha `pomar_alunos.xlsx`.
Seu objetivo é acertar a resposta **e** deixar registrada a fórmula que leva até ela.

> **Usando o Claude do navegador?** Use só o arquivo `GUIA - Estatística (Claude navegador).md`. Ele reúne tudo deste cérebro num arquivo único e portátil (48/48 corretas, Q03–Q50).

## Ordem de leitura obrigatória
1. `00 - Comece aqui (IA).md` (este arquivo): regras e fluxo.
2. `01 - Dataset (Pomar).md`: o que é cada coluna, números de referência e armadilhas do próprio dado.
3. `02 - Padrões e pegadinhas.md`: padrões de enunciado/resposta já identificados. **É o arquivo mais importante.**
4. `03 - Formulário.md`: fórmulas Excel/estatísticas que já funcionaram.
5. `05 - P2: temas e funções das aulas.md`: **só use funções desta lista**.
5b. `06 - P2 planilha: mapa e armadilhas.md`: **onde responder e dados escondidos da planilha da P2** (ler antes de calcular).
6. `04 - Índice de questões.md`: lista de todas as questões resolvidas, com link para `questoes/Qxx.md`.

## Fluxo para cada questão nova
1. **Transcrever** o enunciado literalmente (incluindo alternativas, unidades e casas decimais pedidas).
2. **Dissecar** o enunciado: grife palavras que mudam o cálculo (ver checklist abaixo).
3. **Calcular** sobre a aba `Pomar` (tabela `tbPomar`) com Python/pandas **e** escrever a fórmula Excel equivalente.
4. **Conferir** o resultado das duas formas (pandas = Excel). Se divergir, investigar antes de responder.
5. **Registrar**:
   - `questoes/Qxx.md`: enunciado, interpretação, cálculo, resposta, pegadinhas.
   - aba `Gabarito` do Excel: **só** `Nº-` na coluna A e a resposta com fórmula na coluna B (regras em `03 - Formulário.md`),
     gerada por `scripts/gabarito_simples.py`. Interpretações alternativas ficam só no `questoes/Qxx.md`.
   - Padrão/pegadinha nova → `02 - Padrões e pegadinhas.md`.
   - Fórmula nova → `03 - Formulário.md`.
   - Atualizar `04 - Índice de questões.md`.

## Checklist de leitura do enunciado (palavras que mudam a resposta)
- **amostra × população**: os dados são uma *amostra* de 5.000 árvores. O padrão é usar desvio/variância **amostral** (`DESVPAD.A` / `VAR.A`, n−1), a menos que o enunciado diga “população”.
- **média × mediana × moda**, **média de quê** (por árvore? ponderada por frutos?).
- **filtro**: variedade, mês, intervalo de datas, “acima de”, “pelo menos” (≥) × “mais de” (>).
- **unidade**: m × cm, g × kg, % × proporção (0–1), °Bx.
- **arredondamento**: quantas casas? arredondar só no final.
- **percentual de quê**: % do total, % dentro do grupo, variação percentual.
- **coluna derivada**: ex. produção por árvore = Frutos × Massa (g) → kg/árvore; suco por árvore = Frutos × Massa × Suco%/100.
- **“Pera” é laranja-pera**, não a fruta pera.

## Convenções de nomes
- Questões: `Q01`, `Q02`… Itens: `Q03.1`, `Q03.2`.
- No Gabarito do Excel, a coluna A segue o formato `3-`, `4-`, `5-`…
- Fórmulas Excel são escritas em **português** (o Excel do usuário é pt-BR) e **só com funções das aulas**: `MÉDIA`, `DESVPAD.A`, `CONT.SE`, `DIST.NORM.N`, `INT.CONFIANÇA.T`… Na célula elas ficam gravadas em inglês internamente; no `.md` registrar a versão pt-BR.

## Regra de ouro
Se o enunciado for ambíguo, **não escolha calado**: responda a interpretação mais provável como resposta principal e registre as alternativas (com valor) no `questoes/Qxx.md`, explicando a diferença. O Gabarito leva só a principal.
