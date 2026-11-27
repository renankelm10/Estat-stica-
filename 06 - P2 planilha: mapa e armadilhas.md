# 06 — P2: mapa da planilha e armadilhas

> Arquivo da prova: `Avaliação P2 - Dados v2.xlsx`. **Leia antes de calcular ou preencher qualquer coisa.**
> Regra de ouro: **sempre `tabela[coluna]`**. Nunca colunas inteiras (`A:A`) nem intervalos “até o fim”.

## 1. Abas
| Aba | Conteúdo | Tabela(s) do Excel | Questões |
|---|---|---|---|
| Instruções | Nome, RA, e-mail, Turma (B2:B5) | — | preencher **C2:C5** |
| P-Blocos | blocos de rádio: Bloco, Tipo (Ao vivo/Gravado), Faixa 1–5 (gêneros), Aux1–Aux5 vazias | **`tbRadio`** (A1:L5001, 5.000 blocos) · **`tbGeneros`** (O18:O28, 10 gêneros) | Q01, Q02 |
| D-Lotes | lotes da gráfica: Lote, Material, Defeituosos, Atolamentos, Entre atolamentos (h), Espera (min), Gramatura (g/m²), Espessura (µm), Alvura (%), Tinta (mL), Brilho (GU) | **`tbGrafica`** (A1:K5001, 5.000 lotes) | Q03, Q04, Q05 |
| D-A Gramat | 20 amostras × 10 valores | **`tbAmGramatura`** (A1:K21) | apoio (Q05?) |
| D-A Espess | idem | **`tbAmEspessura`** (A1:K21) | apoio |
| D-A Alvura | idem | **`tbAmAlvura`** (A1:K21) | apoio |
| D-A Tinta | idem | **`tbAmTinta`** (A1:K21) | apoio |
| D-A Brilho | idem | **`tbAmBrilho`** (A1:K21) | apoio |

Gêneros (`tbGeneros`): Rock, MPB, Samba, Pop, Sertanejo, Forró, Rap, Funk, Jazz, Eletrônica.
Colunas D-A: `Amostra`, `Valor 1` … `Valor 10`.

## 2. Onde responder (células desbloqueadas)
| Questão | Aba | Rótulo | **Resposta** | Fórmula exibida em |
|---|---|---|---|---|
| Q01 cód. | P-Blocos | N3 | **O3** (mesclada O3:P3) | — |
| Q01 a–f | P-Blocos | N4:N9 | **O4:O9** | P4:P9 |
| Q02 cód. | P-Blocos | N10 | **O10** (mesclada O10:P10) | — |
| Q02 a–f | P-Blocos | N11:N16 | **O11:O16** | P11:P16 |
| Q03 cód. | D-Lotes | M2 | **N2** (mesclada N2:O2) | — |
| Q03 a–f | D-Lotes | M3:M8 | **N3:N8** | O3:O8 |
| Q04 cód. | D-Lotes | M9 | **N9** (mesclada N9:O9) | — |
| Q04 a–f | D-Lotes | M10:M15 | **N10:N15** | O10:O15 |
| Q05 cód. | D-Lotes | M16 | **N16** (mesclada N16:O16) | — |
| Q05 a–j | D-Lotes | M17:M26 | **N17:N26** | O17:O26 |

- A coluna “Fórmula” já tem `=FÓRMULATEXTO(célula)` → **a resposta TEM de ser fórmula**, não número digitado.
- Linha “cód.” = código da versão da questão (vem no enunciado; confirmar).
- Abas de dados estão **protegidas sem senha**; só a área de resposta e as tabelas estão desbloqueadas.
  **Não** desproteger nem apagar nada; não mexer na coluna “Fórmula”.
- `Aux1`–`Aux5` da `tbRadio`: vazias (bloqueadas pela proteção, mas o usuário **autorizou alterar o arquivo**). Usar como na Aula 10:
  coluna auxiliar com VERDADEIRO/FALSO por linha (`=E([@Tipo]="Gravado";…)`) e responder com `=CONT.SE(tbRadio[AuxN];VERDADEIRO)`.
  Alargar Aux para ≥ 16, senão VERDADEIRO aparece como `#########` (só exibição).
  Uso atual: **Aux3** = perfil Q02 · **Aux4** = perfil Q02 + ≥ 1 Sertanejo · Aux1, Aux2, Aux5 livres.
- 5 faixas ⇔ `tbRadio[Faixa 5]<>""` (conferido: nenhum bloco tem faixa vazia no meio).

## 3. ⚠️ Armadilhas (dados escondidos)
| # | Onde | O que é | Como evitar |
|---|---|---|---|
| 1 | P-Blocos, linhas **5002–6251** | +1.250 blocos **fora da `tbRadio`**, fonte branca (tema “fundo”), invisíveis | usar `tbRadio[...]`; nunca `A:A` / `C2:C6251` |
| 2 | D-Lotes, linhas **5002–6251** | +1.250 lotes **fora da `tbGrafica`**, fonte branca (13.750 células) | usar `tbGrafica[...]` |
| 3 | D-A (todas), colunas **L:P**, linhas 2–21 | 100 valores **fora da tabela**, fonte branca, bem menores (ex.: Gramatura ≈ 71 × ≈ 90 reais) | usar `tbAm…[Valor k]`; nunca a linha inteira `2:2` nem `B2:P21` |
| 4 | D-A Alvura, **E24** | célula com **espaço `" "`** em fonte branca (parece vazia) | não usar `CONT.VALORES` em coluna inteira |
| 5 | `tbRadio` Faixa 4 / Faixa 5 | nem todo bloco tem 5 faixas (Faixa 4 ≈ 66 %, Faixa 5 ≈ 30 % preenchidas) | contar faixas por bloco; vazio ≠ gênero |

**Conferência obrigatória antes de responder:** n da `tbRadio` = 5.000; n da `tbGrafica` = 5.000; cada `tbAm…` = 20 × 10.
Se uma conta usar n = 6.250, 6.251 ou 15 valores por amostra, caiu na armadilha.

## 4. Checklist de preenchimento
0. **4 algarismos significativos no formato da célula**: < 10 % → `0.000%` (6,586 %, 9,180 %); 10–99 % → `0.00%`; ex.: 1,965 → `0.000`, 88,19 → `0.00`. Conferir todos depois de preencher.
1. Dados pessoais em Instruções C2:C5.
2. Código de cada questão na célula “cód.”.
3. Cada subquestão: fórmula na célula de resposta, com `tabela[coluna]` e só funções das aulas (`05 - P2…`).
4. Calcular antes em Python lendo **só as tabelas** (openpyxl: ler `ws.tables[...]`.ref) e conferir com o Excel recalculado.
5. **Não entregar o arquivo salvo pelo LibreOffice** (perde o estilo das tabelas, desbloqueia células, mexe em larguras).
   Preencher com openpyxl e gravar os resultados com `python scripts/injetar_valores.py entrada.xlsx saida.xlsx`.
   Depois auditar célula a célula contra o original (valores, formatos, fontes, bloqueio, tabelas, mesclagens).
6. Não alterar nada fora das células de resposta. Só gravar no arquivo com autorização do usuário.
