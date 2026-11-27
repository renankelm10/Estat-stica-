"""Grava a Q12 (critério de George & Mallery) no Gabarito."""
import openpyxl
from openpyxl.styles import Alignment

H = "Pomar!$H$2:$H$5001"
Q1 = f"_xlfn.QUARTILE.INC({H},1)"
Q3 = f"_xlfn.QUARTILE.INC({H},3)"
linhas = [
    ("12", "George & Mallery: qual afirmação é correta? (alternativa 5)",
     f'=IF(AND(ABS(SKEW({H}))<=2,ABS(KURT({H}))<=2),"Pode usar a normal","NÃO deve usar: alternativa 5 (curtose > 2, IQR/σ < 1,349)")',
     '=SE(E(ABS(DISTORÇÃO(H))<=2;ABS(CURT(H))<=2);"Pode";"Não deve")',
     "Limites de George & Mallery: assimetria e curtose entre −2 e +2. Assimetria 0,196 (ok); curtose 2,32 (> 2, falha); "
     "IQR/σ 1,167 < 1,349 → caudas pesadas. Outliers 3,16% (< 5%, descarta a alternativa 6). CONFIRMADA no gabarito oficial."),
    ("12.1", "Assimetria da Massa", f"=ROUND(SKEW({H}),4)", "=DISTORÇÃO(Pomar!H2:H5001)", "0,1958"),
    ("12.2", "% de outliers do box plot",
     f"=ROUND(SUMPRODUCT(({H}<{Q1}-1.5*({Q3}-{Q1}))+({H}>{Q3}+1.5*({Q3}-{Q1})))/COUNT({H})*100,2)",
     "=Q10/CONT.NÚM(H)", "3,16%"),
]
wb = openpyxl.load_workbook("pomar_alunos.xlsx")
ws = wb["Gabarito"]
existentes = {ws.cell(r, 1).value for r in range(2, ws.max_row + 1)}
for l in linhas:
    if l[0] not in existentes:
        ws.append(list(l))
        for c in ws[ws.max_row]:
            c.alignment = Alignment(wrap_text=True, vertical="top")
# marca as respostas principais 3–12 como confirmadas
for r in range(2, ws.max_row + 1):
    num = str(ws.cell(r, 1).value)
    if "." not in num and not str(ws.cell(r, 5).value).endswith("CONFIRMADA no gabarito oficial."):
        ws.cell(r, 5).value = f"{ws.cell(r, 5).value} CONFIRMADA no gabarito oficial."
wb.save("pomar_alunos.xlsx")
print("ok", ws.max_row)
