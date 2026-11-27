"""Gerencia a aba 'Gabarito' de pomar_alunos.xlsx.

Uso:
  python scripts/gabarito.py init
  python scripts/gabarito.py add "<Nº>" "<Questão>" "<Fórmula Excel EN, ex: =AVERAGE(Pomar!I2:I5001)>" "<Fórmula pt-BR texto>" "<Explicação>"

A fórmula viva é gravada na coluna 'Resposta' (o Excel calcula ao abrir);
a coluna 'Fórmula' guarda o texto pt-BR para leitura.
"""
import sys
from pathlib import Path

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

ARQ = Path(__file__).resolve().parent.parent / "pomar_alunos.xlsx"
ABA = "Gabarito"
CAB = ["Nº", "Questão / item", "Resposta", "Fórmula (pt-BR)", "Explicação / pegadinha"]
LARG = [8, 50, 18, 70, 70]


def init():
    wb = openpyxl.load_workbook(ARQ)
    if ABA in wb.sheetnames:
        print("Aba já existe.")
        return
    ws = wb.create_sheet(ABA)  # criada no final
    ws.append(CAB)
    for i, c in enumerate(ws[1]):
        c.font = Font(bold=True, color="FFFFFF")
        c.fill = PatternFill("solid", fgColor="E07B00")
        c.alignment = Alignment(vertical="center")
        ws.column_dimensions[c.column_letter].width = LARG[i]
    ws.freeze_panes = "A2"
    wb.save(ARQ)
    print("Aba Gabarito criada.")


def add(num, questao, formula_en, formula_pt, explic):
    wb = openpyxl.load_workbook(ARQ)
    ws = wb[ABA]
    ws.append([str(num), questao, formula_en, formula_pt, explic])
    for c in ws[ws.max_row]:
        c.alignment = Alignment(wrap_text=True, vertical="top")
    wb.save(ARQ)
    print(f"Linha {ws.max_row} adicionada: {num}")


if __name__ == "__main__":
    if sys.argv[1] == "init":
        init()
    elif sys.argv[1] == "add":
        add(*sys.argv[2:7])
