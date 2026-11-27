"""Recria a aba 'Gabarito' de pomar_alunos.xlsx com fórmulas SIMPLES.

Padrão de escrita:
  - colunas da planilha sempre por referência estruturada: tbPomar[Massa (g)]
  - uma função por fórmula sempre que possível; contas grandes são quebradas em
    linhas auxiliares (Q1, Q3, IQR, limites…) e as fórmulas seguintes apontam para
    a célula da resposta anterior ({média} vira C3, por exemplo)
  - sem ARRED: o arredondamento é só formato de número da célula

Cada linha é escrita UMA vez, em pt-BR. O script traduz para a forma interna do
Excel (inglês, vírgula como separador) e grava a fórmula viva na coluna Resposta;
o texto pt-BR (já com as células resolvidas) vai para a coluna Fórmula.

Uso: python scripts/gabarito_simples.py
"""
import re
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

ARQ = Path(__file__).resolve().parent.parent / "pomar_alunos.xlsx"
M = "tbPomar[Massa (g)]"

# (chave, Nº, pergunta, fórmula pt-BR, formato, explicação)
# Nº vazio = linha auxiliar; ("SEÇÃO", título) = linha de título
L = [
    ("SEÇÃO", "Questionário 1: Massa (g) dos frutos (tabela tbPomar)  |  ✅ 10/10 no gabarito oficial"),
    ("n", "", "n (nº de árvores)", f"=CONT.NÚM({M})", "0", "Auxiliar."),
    ("med", "3", "Valor médio da massa", f"=MÉDIA({M})", "0.00", "183,60 g."),
    ("dp", "4", "Desvio-padrão (é amostra)", f"=DESVPAD.A({M})", "0.00",
     "“Lembrando que é amostra” → DESVPAD.A (n−1). 20,74 g."),
    ("moda", "5", "Valor mais frequente (moda)", f"=MODO.ÚNICO({M})", "0.0", "187,7 g (22 vezes)."),
    ("lo1", "", "média − 1 DP", "={med}-{dp}", "0.00", "Auxiliar."),
    ("hi1", "", "média + 1 DP", "={med}+{dp}", "0.00", "Auxiliar."),
    ("q6", "6", "% a no máximo 1 DP da média (inclusivo)",
     f'=CONT.SES({M};">="&{{lo1}};{M};"<="&{{hi1}})/{{n}}', "0.00%",
     "Inclusivo → >= e <=. 73,80 %."),
    ("q7", "7", "Nº com massa ≥ 190 e < 210", f'=CONT.SES({M};">=190";{M};"<210")', "0",
     "“Pelo menos” = >= ; “menos de” = < . 1.348."),
    ("p8", "", "P(190 ≤ X < 210) na normal", "=DIST.NORM.N(210;{med};{dp};VERDADEIRO)-DIST.NORM.N(190;{med};{dp};VERDADEIRO)",
     "0.0000", "Auxiliar: 0,2773."),
    ("q8", "8", "Nº esperado na faixa pela normal", "={p8}*{n}", "0", "1.386,4 → 1.386."),
    ("q9", "9", "Curtose (achatamento)", f"=CURT({M})", "0.0000", "Em excesso (normal = 0). 2,3200."),
    ("q1", "", "Q1", f"=QUARTIL.INC({M};1)", "0.0", "Auxiliar: 171,2."),
    ("q3", "", "Q3", f"=QUARTIL.INC({M};3)", "0.0", "Auxiliar: 195,4."),
    ("iqr", "", "IQR = Q3 − Q1", "={q3}-{q1}", "0.0", "Auxiliar: 24,2."),
    ("li", "", "Limite inferior = Q1 − 1,5·IQR", "={q1}-1,5*{iqr}", "0.0", "Auxiliar: 134,9."),
    ("ls", "", "Limite superior = Q3 + 1,5·IQR", "={q3}+1,5*{iqr}", "0.0", "Auxiliar: 231,7."),
    ("q10", "10", "Nº de atípicas do box plot", f'=CONT.SE({M};"<"&{{li}})+CONT.SE({M};">"&{{ls}})', "0",
     "69 abaixo + 89 acima = 158."),
    ("q11", "11", "IQR ÷ desvio-padrão", "={iqr}/{dp}", "0.0000", "1,1667 (normal = 1,349)."),
    ("ass", "", "Assimetria", f"=DISTORÇÃO({M})", "0.0000", "Auxiliar: 0,196."),
    ("q12", "12", "George & Mallery: pode usar a normal?",
     '=SE(E(ABS({ass})<=2;ABS({q9})<=2);"Pode usar";"Não deve usar (alternativa 5)")', "@",
     "Assimetria ok, curtose 2,32 > 2 → não deve usar."),

    ("SEÇÃO", "Questionário 2: Ônibus Intercamp, normal com média 32 e DP 6 (diurna) / 24 e 4 (noturna)  |  ✅ 8/8"),
    ("q13", "13", "P(viagem ≤ 25 min)", "=DIST.NORM.N(25;32;6;VERDADEIRO)", "0.00%", "12,17 %."),
    ("q14", "14", "z de 42 min (sinal = sentido)", "=PADRONIZAR(42;32;6)", "+0.00;-0.00", "+1,67 → acima da média."),
    ("q15", "15", "P(viagem > 42 min)", "=1-DIST.NORM.N(42;32;6;VERDADEIRO)", "0.00%", "4,78 %."),
    ("q16", "16", "P(28 < viagem < 38)", "=DIST.NORM.N(38;32;6;VERDADEIRO)-DIST.NORM.N(28;32;6;VERDADEIRO)",
     "0.00%", "58,89 %."),
    ("q17", "17", "P(média < viagem < 36)", "=DIST.NORM.N(36;32;6;VERDADEIRO)-0,5", "0.00%",
     "Acumulada até a média = 0,5. 24,75 %."),
    ("q18a", "", "P(viagem < 22)", "=DIST.NORM.N(22;32;6;VERDADEIRO)", "0.00%", "Auxiliar: 4,78 %."),
    ("q18b", "", "P(viagem > 40)", "=1-DIST.NORM.N(40;32;6;VERDADEIRO)", "0.00%", "Auxiliar: 9,12 %."),
    ("q18", "18", "P(< 22 ou > 40)", "={q18a}+{q18b}", "0.00%", "Situações excludentes → soma. 13,90 %."),
    ("p19", "", "P(viagem ≥ 45)", "=1-DIST.NORM.N(45;32;6;VERDADEIRO)", "0.00%", "Auxiliar: 1,51 %."),
    ("q19", "19", "Viagens com multa em 900", "={p19}*900", "0", "13,6 → 14 viagens."),
    ("zd", "", "z da diurna (41 min, linha 32/6)", "=PADRONIZAR(41;32;6)", "0.00", "Auxiliar: 1,50."),
    ("zn", "", "z da noturna (31 min, linha 24/4)", "=PADRONIZAR(31;24;4)", "0.00", "Auxiliar: 1,75."),
    ("q20", "20", "Qual viagem é mais fora do padrão?",
     '=SE({zn}>{zd};"Noturna: 1,75 DP contra 1,50 (alternativa 1)";"Diurna")', "@",
     "Compara pelo z de cada linha. Chances: noturna 4,006 % < diurna 6,681 %."),
]

PT_EN = [  # ordem importa: nomes mais longos primeiro
    ("CONT.SES", "COUNTIFS"), ("CONT.SE", "COUNTIF"), ("CONT.NÚM", "COUNT"),
    ("DESVPAD.A", "_xlfn.STDEV.S"), ("MODO.ÚNICO", "_xlfn.MODE.SNGL"),
    ("DIST.NORM.N", "_xlfn.NORM.DIST"), ("QUARTIL.INC", "_xlfn.QUARTILE.INC"),
    ("PADRONIZAR", "STANDARDIZE"), ("DISTORÇÃO", "SKEW"), ("CURT", "KURT"),
    ("MÉDIA", "AVERAGE"), ("SE", "IF"), ("E", "AND"),
]


def para_excel(f):
    """pt-BR → forma interna (inglês, separador vírgula), sem mexer em texto entre aspas."""
    partes = re.split(r'("[^"]*")', f)
    for i in range(0, len(partes), 2):  # só fora das aspas
        p = partes[i]
        for pt, en in PT_EN:
            p = re.sub(rf"(?<![\w.\[]){re.escape(pt)}\(", en + "(", p)
        p = re.sub(r"(\d),(\d)", r"\1.\2", p)
        p = p.replace(";", ",").replace("VERDADEIRO", "TRUE")
        partes[i] = p
    return "".join(partes)


def main():
    wb = openpyxl.load_workbook(ARQ)
    if "Gabarito" in wb.sheetnames:
        del wb["Gabarito"]
    ws = wb.create_sheet("Gabarito")
    cab = ["Nº", "Pergunta", "Resposta", "Fórmula (pt-BR)", "Observação"]
    ws.append(cab)
    for i, (c, w) in enumerate(zip(ws[1], [6, 44, 22, 78, 52])):
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="E07B00")
        ws.column_dimensions[c.column_letter].width = w
    ws.freeze_panes = "A2"

    # 1ª passada: endereço de cada chave
    cel, r = {}, 2
    for item in L:
        if item[0] != "SEÇÃO":
            cel[item[0]] = f"C{r}"
        r += 1

    cinza = Font(color="808080", italic=True)
    for item in L:
        if item[0] == "SEÇÃO":
            ws.append([None, item[1]])
            row = ws[ws.max_row]
            for c in row:
                c.fill = PatternFill("solid", fgColor="FCE4CC")
            row[1].font = Font(bold=True)
            continue
        chave, num, perg, pt, fmt, obs = item
        pt = pt.format(**cel)
        ws.append([num, perg, para_excel(pt), pt, obs])
        row = ws[ws.max_row]
        row[2].number_format = fmt
        row[2].alignment = Alignment(horizontal="right")
        row[2].font = Font(bold=bool(num))
        for c in (row[1], row[3], row[4]):
            c.alignment = Alignment(wrap_text=True, vertical="top")
        if not num:
            for c in row:
                if c.column != 3:
                    c.font = cinza
    wb.save(ARQ)
    print("Gabarito recriado:", ws.max_row - 1, "linhas")


if __name__ == "__main__":
    main()
