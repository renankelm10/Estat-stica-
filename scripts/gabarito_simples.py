"""Recria a aba 'Gabarito' de pomar_alunos.xlsx no formato mais básico possível:

    A        B
    3-       <resposta, com a fórmula na célula>
    4-       ...

Sem cabeçalho, cores ou linhas auxiliares. Colunas sempre como tbPomar[Coluna].
As fórmulas são escritas em pt-BR aqui e traduzidas para a forma interna do Excel.
Depois de rodar, recalcule com o LibreOffice para gravar os valores (ver README).

Uso: python scripts/gabarito_simples.py
"""
import re
from pathlib import Path

import openpyxl

ARQ = Path(__file__).resolve().parent.parent / "pomar_alunos.xlsx"
M = "tbPomar[Massa (g)]"
Q1 = f"QUARTIL.INC({M};1)"
Q3 = f"QUARTIL.INC({M};3)"

# (nº, fórmula pt-BR, formato). B1 = média (Q3), B2 = desvio-padrão (Q4).
L = [
    ("3", f"=MÉDIA({M})", "0.00"),
    ("4", f"=DESVPAD.A({M})", "0.00"),
    ("5", f"=MODO.ÚNICO({M})", "0.0"),
    ("6", f'=CONT.SES({M};">="&B1-B2;{M};"<="&B1+B2)/CONT.NÚM({M})', "0.00%"),
    ("7", f'=CONT.SES({M};">=190";{M};"<210")', "0"),
    ("8", f"=(DIST.NORM.N(210;B1;B2;VERDADEIRO)-DIST.NORM.N(190;B1;B2;VERDADEIRO))*CONT.NÚM({M})", "0"),
    ("9", f"=CURT({M})", "0.0000"),
    ("10", f'=CONT.SE({M};"<"&{Q1}-1,5*({Q3}-{Q1}))+CONT.SE({M};">"&{Q3}+1,5*({Q3}-{Q1}))', "0"),
    ("11", f"=({Q3}-{Q1})/B2", "0.0000"),
    ("12", f'=SE(CURT({M})>2;"Não deve usar a normal (alternativa 5)";"Pode usar a normal")', "General"),
    ("13", "=DIST.NORM.N(25;32;6;VERDADEIRO)", "0.00%"),
    ("14", "=PADRONIZAR(42;32;6)", "0.00"),
    ("15", "=1-DIST.NORM.N(42;32;6;VERDADEIRO)", "0.00%"),
    ("16", "=DIST.NORM.N(38;32;6;VERDADEIRO)-DIST.NORM.N(28;32;6;VERDADEIRO)", "0.00%"),
    ("17", "=DIST.NORM.N(36;32;6;VERDADEIRO)-DIST.NORM.N(32;32;6;VERDADEIRO)", "0.00%"),
    ("18", "=DIST.NORM.N(22;32;6;VERDADEIRO)+1-DIST.NORM.N(40;32;6;VERDADEIRO)", "0.00%"),
    ("19", "=(1-DIST.NORM.N(45;32;6;VERDADEIRO))*900", "0"),
    ("20", '=SE(PADRONIZAR(31;24;4)>PADRONIZAR(41;32;6);"Alternativa 1: noturna (1,75 DP contra 1,50)";"Diurna")', "General"),
]

PT_EN = [  # nomes mais longos primeiro
    ("CONT.SES", "COUNTIFS"), ("CONT.SE", "COUNTIF"), ("CONT.NÚM", "COUNT"),
    ("DESVPAD.A", "_xlfn.STDEV.S"), ("MODO.ÚNICO", "_xlfn.MODE.SNGL"),
    ("DIST.NORM.N", "_xlfn.NORM.DIST"), ("QUARTIL.INC", "_xlfn.QUARTILE.INC"),
    ("PADRONIZAR", "STANDARDIZE"), ("CURT", "KURT"), ("MÉDIA", "AVERAGE"), ("SE", "IF"),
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
    ws = wb.create_sheet("Gabarito")
    for num, pt, fmt in L:
        ws.append([f"{num}-", para_excel(pt)])
        ws.cell(ws.max_row, 2).number_format = fmt
    ws.column_dimensions["B"].width = 14
    wb.save(ARQ)
    print("Gabarito recriado:", ws.max_row, "linhas")


if __name__ == "__main__":
    main()
