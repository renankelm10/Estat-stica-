# P2 · Q02 — Rádio universitária (arranjo com repetição) · cód. 3735

> Aba `P-Blocos`, respostas em O10:O16. Status: ⏳ aguardando gabarito.

## Enunciado (literal, resumido do aluno)
Na rádio universitária cada bloco registrado traz a forma de transmissão (ao vivo ou gravado) e os gêneros das faixas tocadas (10 gêneros no acervo), na ordem em que foram tocadas.
Considere um bloco **gravado** em que cada uma das **5 faixas** recebe um gênero escolhido livremente no acervo, **podendo repetir** gênero, em que a **ordem** das faixas distingue um bloco de outro. Condição de interesse: **ao menos uma faixa é de Sertanejo**. Nos registros, perfil = blocos gravados com 5 faixas. Usar **4 algarismos significativos** nos não inteiros e probabilidades em **%**. “Verifique se há falta de informação no enunciado.”

- 2-a) Entre todas as montagens possíveis, quantas atendem a condição?
- 2-b) Quantas montagens diferentes de 5 faixas (com repetição) são possíveis?
- 2-c) Nos registros, entre os blocos do perfil, quantos atendem a condição?
- 2-d) Nos registros, quantos blocos se encaixam no perfil?
- 2-e) Probabilidade teórica da condição.
- 2-f) Frequência relativa observada da condição no perfil.

## Interpretação
- Ordem importa + pode repetir → **arranjo com repetição** → `PERMUTAS(n;k)` = nᵏ.
- “Ao menos um” → complemento: total − nenhum Sertanejo = 10⁵ − 9⁵.
- Perfil nos dados: `Tipo = "Gravado"` e 5 faixas (Faixa 5 preenchida; conferido: nenhum bloco tem faixa vazia no meio).
- Falta de informação: só o **código** (dado pelo aluno: 3735). O resto está completo.
- Método da Aula 10: **colunas auxiliares** na própria `tbRadio` com VERDADEIRO/FALSO por linha, depois `CONT.SE(...;VERDADEIRO)`.
  O usuário autorizou alterar o arquivo.
  - **Aux3** (perfil): `=E([@Tipo]="Gravado";CONT.VALORES(tbRadio[@[Faixa 1]:[Faixa 5]])=5)` → 706 VERDADEIRO
  - **Aux4** (perfil + ≥ 1 Sertanejo): `=E([@Aux3];CONT.SE(tbRadio[@[Faixa 1]:[Faixa 5]];"Sertanejo")>=1)` → 352 VERDADEIRO

## Respostas (células da aba P-Blocos)
| Item | Célula | Resposta | Fórmula |
|---|---|---|---|
| cód. | O10 | 3735 | — |
| 2-a | O11 | **40.951** | `=PERMUTAS(10;5)-PERMUTAS(9;5)` |
| 2-b | O12 | **100.000** | `=PERMUTAS(10;5)` |
| 2-c | O13 | **352** | `=CONT.SE(tbRadio[Aux4];VERDADEIRO)` |
| 2-d | O14 | **706** | `=CONT.SE(tbRadio[Aux3];VERDADEIRO)` |
| 2-e | O15 | **40,95 %** | `=O11/O12` |
| 2-f | O16 | **49,86 %** (352/706) | `=O13/O14` |

Alternativa sem colunas auxiliares (se não puder alterar a tabela): `{=SOMA((tbRadio[Tipo]="Gravado")*(tbRadio[Faixa 5]<>""))}` para o 2-d.

## Armadilhas evitadas
- Linhas 5002–6251 escondidas (fonte branca): com elas daria 886 e 427 (errado). Só `tbRadio[...]`.
- 5.000 blocos na tabela: 2.377 gravados; 3/4/5 faixas = 1.712 / 1.787 / 1.501.
