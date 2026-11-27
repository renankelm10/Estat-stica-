# Estatística: segundo cérebro para IAs

Guia para qualquer IA (Claude, Gemini, ChatGPT…) resolver questionários de **estatística descritiva sobre planilhas Excel** sem cair nas pegadinhas.

## 🤖 Se você é uma IA, comece aqui
1. Leia **[`GUIA - Estatística (Claude navegador).md`](GUIA%20-%20Estat%C3%ADstica%20(Claude%20navegador).md)** inteiro. Ele é autossuficiente.
2. Siga as **regras da seção 1**. A principal: **nunca calcule de cabeça**, rode o script Python da seção 5 na planilha enviada.
3. Use a tabela de tradução (seção 2) para converter a linguagem do enunciado em termo estatístico.
4. Confira as pegadinhas (seção 3) antes de responder.

Link direto (raw) para o guia, para IAs que leem por URL:
`https://raw.githubusercontent.com/renankelm10/Estat-stica-/main/GUIA%20-%20Estat%C3%ADstica%20(Claude%20navegador).md`

## Estrutura
| Arquivo | Conteúdo |
|---|---|
| `GUIA - Estatística (Claude navegador).md` | **Guia único e portátil**: regras, tradução, pegadinhas, roteiro, script e fórmulas |
| `00 - Comece aqui (IA).md` | Fluxo detalhado de trabalho por questão |
| `01 - Dataset (Pomar).md` | Dicionário e estatísticas da planilha de exemplo |
| `02 - Padrões e pegadinhas.md` | Padrões e pegadinhas, com a questão de origem |
| `03 - Formulário.md` | Fórmulas Excel pt-BR ↔ estatística |
| `04 - Índice de questões.md` | Questões resolvidas e status |
| `Prompt IA - Estatística.docx` | Prompt básico para colar em qualquer IA + link do repositório |
| `06 - P2 planilha: mapa e armadilhas.md` | **Mapa da planilha da P2**: abas, tabelas, células de resposta e dados escondidos |
| `05 - P2: temas e funções das aulas.md` | Temas da P2 e **funções permitidas** (extraídas das Aulas 09–14) |
| `questoes/` | Resolução detalhada por bloco de questões |
| `scripts/gabarito_simples.py` | Recria a aba `Gabarito` (A = `3-`, B = resposta com fórmula `tbPomar[Coluna]`) |
| `pomar_alunos.xlsx` | Planilha de exemplo + aba `Gabarito` (Q03–Q50) e aba `Cookies` com fórmulas vivas |

## Histórico de validação
| Questionário | Resultado |
|---|---|
| 1: Pomar de laranjas / Massa dos frutos (Q03–Q12) | ✅ 10/10 |
| 2: Ônibus Intercamp / normal teórica (Q13–Q20) | ✅ 8/8 |
| 3: Acidez Hamlin / normal inversa × amostra (Q21–Q28) | ✅ 8/8 |
| 4: Arroz / erro de amostragem (Q29–Q34) | ✅ 6/6 |
| 5: Estágios / tamanho de amostra (Q35–Q39) | ✅ 5/5 |
| 6: Cookies / t de Student (Q40–Q45) | ✅ 6/6 |
| 7: Biblioteca / proporção (Q46–Q50) | ✅ 5/5 |
