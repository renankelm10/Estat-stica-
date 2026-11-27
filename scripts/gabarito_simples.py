"""Recria a aba 'Gabarito' de pomar_alunos.xlsx no formato mais básico possível:

    A        B
    3-       <resposta, com a fórmula na célula>
    4-       ...

Sem cabeçalho, cores ou linhas auxiliares. Colunas sempre como tbPomar[Coluna].
Só funções que aparecem nas aulas (lista em "03 - Formulário.md").
As fórmulas são escritas em pt-BR aqui e traduzidas para a forma interna do Excel.
Depois de rodar, recalcule com o LibreOffice para gravar os valores (ver README).

Uso: python scripts/gabarito_simples.py
"""
import re
from pathlib import Path

import openpyxl
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.worksheet.formula import ArrayFormula

ARQ = Path(__file__).resolve().parent.parent / "pomar_alunos.xlsx"
M = "tbPomar[Massa (g)]"
Q1 = f"QUARTIL.INC({M};1)"
Q3 = f"QUARTIL.INC({M};3)"

# (nº, fórmula pt-BR, formato). B1 = média (Q3), B2 = desvio-padrão (Q4).
L = [
    ("3", f"=MÉDIA({M})", "0.00"),
    ("4", f"=DESVPAD.A({M})", "0.00"),
    ("5", f"=MODO.MULT({M})", "0.0"),
    ("6", f'=(CONT.SE({M};">="&B1-B2)-CONT.SE({M};">"&B1+B2))/CONT.VALORES({M})', "0.00%"),
    ("7", f'=CONT.SE({M};">=190")-CONT.SE({M};">=210")', "0"),
    ("8", f"=(DIST.NORM.N(210;B1;B2;VERDADEIRO)-DIST.NORM.N(190;B1;B2;VERDADEIRO))*CONT.VALORES({M})", "0"),
    ("9", f"=CURT({M})", "0.0000"),
    ("10", f'=CONT.SE({M};"<"&{Q1}-1,5*({Q3}-{Q1}))+CONT.SE({M};">"&{Q3}+1,5*({Q3}-{Q1}))', "0"),
    ("11", f"=({Q3}-{Q1})/B2", "0.0000"),
    # Múltipla escolha / discursiva: só o número que justifica a resposta, sem texto.
    ("12", f"=CURT({M})", "0.0000"),  # 2,32 > 2 → alternativa 5
    ("13", "=DIST.NORM.N(25;32;6;VERDADEIRO)", "0.00%"),
    ("14", "=PADRONIZAR(42;32;6)", "0.00"),
    ("15", "=1-DIST.NORM.N(42;32;6;VERDADEIRO)", "0.00%"),
    ("16", "=DIST.NORM.N(38;32;6;VERDADEIRO)-DIST.NORM.N(28;32;6;VERDADEIRO)", "0.00%"),
    ("17", "=DIST.NORM.N(36;32;6;VERDADEIRO)-DIST.NORM.N(32;32;6;VERDADEIRO)", "0.00%"),
    ("18", "=DIST.NORM.N(22;32;6;VERDADEIRO)+1-DIST.NORM.N(40;32;6;VERDADEIRO)", "0.00%"),
    ("19", "=(1-DIST.NORM.N(45;32;6;VERDADEIRO))*900", "0"),
    ("20", "=PADRONIZAR(31;24;4)", "0.00"),  # 1,75 > 1,50 da diurna → alternativa 1
    # Q21–Q28: acidez Hamlin, referência histórica N(0,88; 0,12). Linha B19 = Q21, B21 = Q23, B24 = Q26, B25 = Q27.
    ("21", "=INV.NORM.N(0,1;0,88;0,12)", "0.0000"),
    ("22", "=PADRONIZAR(B19;0,88;0,12)", "0.0000"),
    ("23", "=INV.NORM.N(0,85;0,88;0,12)", "0.0000"),
    ("24", "=INV.NORM.N(0,005;0,88;0,12)", "0.0000"),
    ("25", "=INV.NORMP.N(0,9)", "0.0000"),
    ("26", '{=SOMA((tbPomar[Variedade]="Hamlin")*(tbPomar[Acidez (%)]>=B21))/CONT.SE(tbPomar[Variedade];"Hamlin")}', "0.00%"),
    ("27", '{=INV.NORM.N(0,85;MÉDIA(SE(tbPomar[Variedade]="Hamlin";tbPomar[Acidez (%)]));DESVPAD.A(SE(tbPomar[Variedade]="Hamlin";tbPomar[Acidez (%)])))}', "0.0000"),
    ("28", "=B24", "0.00%"),  # 12,93% < 15% → alternativa 3
    # Q29–Q32: arroz, σ conhecido = 18 g, n = 20, média 212 g, 95% → z. B28 = Q30.
    ("29", "=ABS(INV.NORMP.N(0,025))", "0.00"),
    ("30", "=INT.CONFIANÇA.NORM(0,05;18;20)", "0.00"),
    ("31", "=212-B28", "0.00"),
    ("32", "=INT.CONFIANÇA.NORM(0,05;18;80)", "0.00"),
    ("33", "=INT.CONFIANÇA.NORM(0,1;18;20)", "0.00"),
    ("34", "=B29", "0.00"),  # limite inferior 204,11 > 200 → alternativa 6
    # Q35–Q38: tamanho de amostra, σ = 14 (cadastro completo), e = 2, 95%. B33 = Q35.
    ("35", "=ABS(INV.NORMP.N(0,025))", "0.00"),
    ("36", "=ARREDONDAR.PARA.CIMA((B33*14/2)^2;0)", "0"),
    ("37", "=ARREDONDAR.PARA.CIMA((B33*14/1)^2;0)", "0"),
    ("38", "=ARREDONDAR.PARA.CIMA((INV.NORMP.N(0,05)*14/2)^2;0)", "0"),
    ("39", "=INT.CONFIANÇA.NORM(0,05;14;2000/8)", "0.00"),  # n = 250 questionários
    # Q40–Q43: cookies, amostra-piloto (aba Cookies, tabela tbCookies), σ desconhecido → t, 99%. B38 = Q40, B40 = Q42.
    ("40", "=DESVPAD.A(tbCookies[Massa (g)])", "0.00"),
    ("41", "=INV.T.BC(0,01;CONT.VALORES(tbCookies[Massa (g)])-1)", "0.0000"),
    ("42", "=INT.CONFIANÇA.T(0,01;B38;CONT.VALORES(tbCookies[Massa (g)]))", "0.00"),
    ("43", "=MÉDIA(tbCookies[Massa (g)])+B40", "0.00"),
    # Q44: com t o n depende do próprio t → iteração (Aula 14). 15 → 79 → 62 → 63 → 63 (parou): gl = 62.
    ("44", "=ARREDONDAR.PARA.CIMA((INV.T.BC(0,01;62)*B38/1,5)^2;0)", "0"),
    ("45", "=B42", "0"),  # 63 cookies (com z daria 59) → alternativa 4
    # Q46–Q49: proporção, p = 247/380 = 0,65, n = 380, 95%. σ da proporção = RAIZ(p*q). B44 = Q46.
    ("46", "=INT.CONFIANÇA.NORM(0,05;RAIZ(0,65*0,35);380)", "0.00%"),
    ("47", "=0,65-B44", "0.00%"),
    ("48", "=ARREDONDAR.PARA.CIMA((ABS(INV.NORMP.N(0,025))/0,03)^2*0,65*0,35;0)", "0"),
    ("49", "=ARREDONDAR.PARA.CIMA((ABS(INV.NORMP.N(0,025))/0,03)^2*0,5*0,5;0)", "0"),
    ("50", "=ARREDONDAR.PARA.CIMA((ABS(INV.NORMP.N(0,005))/0,03)^2*0,5*0,5;0)", "0"),
]

# Dados que vêm no enunciado viram uma aba com tabela, para usar tabela[coluna].
DADOS = {
    "Cookies": ("tbCookies", "Massa (g)",
                [34.5, 40.1, 26.2, 31.7, 36.3, 35.7, 36.9, 32.7, 36.2, 40.4, 35.3, 36.7, 29.8, 25.2, 31.1]),
}

PT_EN = [  # nomes mais longos primeiro
    ("CONT.VALORES", "COUNTA"), ("CONT.SE", "COUNTIF"), ("SOMA", "SUM"), ("MODO.MULT", "_xlfn.MODE.MULT"),
    ("DESVPAD.A", "_xlfn.STDEV.S"),
    ("DIST.NORM.N", "_xlfn.NORM.DIST"), ("QUARTIL.INC", "_xlfn.QUARTILE.INC"),
    ("INV.NORM.N", "_xlfn.NORM.INV"), ("INV.NORMP.N", "_xlfn.NORM.S.INV"), ("INT.CONFIANÇA.NORM", "_xlfn.CONFIDENCE.NORM"), ("ARREDONDAR.PARA.CIMA", "ROUNDUP"), ("RAIZ", "SQRT"),
    ("INT.CONFIANÇA.T", "_xlfn.CONFIDENCE.T"), ("INV.T.BC", "_xlfn.T.INV.2T"),
    ("PADRONIZAR", "STANDARDIZE"), ("CURT", "KURT"), ("MÉDIA", "AVERAGE"), ("SE", "IF"), ("E", "AND"),
]


def para_excel(f):
    """pt-BR → forma interna (inglês, separador vírgula), sem mexer em texto entre aspas."""
    partes = re.split(r'("[^"]*")', f)
    for i in range(0, len(partes), 2):
        p = partes[i]
        for pt, en in PT_EN:
            p = re.sub(rf"(?<![\w.\[]){re.escape(pt)}\(", en + "(", p)
        p = re.sub(r"(\d),(\d)", r"\1.\2", p)
        partes[i] = p.replace(";", ",").replace("VERDADEIRO", "TRUE")
    return "".join(partes)


def main():
    wb = openpyxl.load_workbook(ARQ)
    if "Gabarito" in wb.sheetnames:
        del wb["Gabarito"]
    for aba, (tab, col, vals) in DADOS.items():
        if aba in wb.sheetnames:
            continue
        ws = wb.create_sheet(aba)
        ws.append([col])
        for v in vals:
            ws.append([v])
        tb = Table(displayName=tab, ref=f"A1:A{len(vals) + 1}")
        tb.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showRowStripes=True)
        ws.add_table(tb)
    ws = wb.create_sheet("Gabarito")
    for num, pt, fmt in L:
        if pt.startswith("{"):  # fórmula matricial (Ctrl+Shift+Enter): {=...}
            ws.append([f"{num}-", None])
            r = ws.max_row
            ws.cell(r, 2).value = ArrayFormula(f"B{r}", para_excel(pt[1:-1]))
        else:
            ws.append([f"{num}-", para_excel(pt)])
        ws.cell(ws.max_row, 2).number_format = fmt
    ws.column_dimensions["B"].width = 14
    wb.save(ARQ)
    print("Gabarito recriado:", ws.max_row, "linhas")


if __name__ == "__main__":
    main()
