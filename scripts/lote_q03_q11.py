"""Grava no Gabarito as questões 3 a 11 (variável Massa (g), coluna H)."""
import openpyxl
from openpyxl.styles import Alignment

ARQ = "pomar_alunos.xlsx"
H = "Pomar!$H$2:$H$5001"
MED = f"AVERAGE({H})"
S = f"_xlfn.STDEV.S({H})"
Q1 = f"_xlfn.QUARTILE.INC({H},1)"
Q3 = f"_xlfn.QUARTILE.INC({H},3)"

linhas = [
    ("3", "Valor médio da massa média dos frutos na amostra",
     f"=ROUND({MED},2)", "=MÉDIA(Pomar!H2:H5001)",
     "Média aritmética simples da coluna Massa. Resultado 183,6001 g ≈ 183,60 g."),
    ("4", "Quanto a massa costuma se afastar da média (1 desvio-padrão) — AMOSTRA",
     f"=ROUND({S},2)", "=DESVPAD.A(Pomar!H2:H5001)",
     "'Lembrando que é amostra' = pegadinha → DP amostral (n−1). 20,7426 g."),
    ("4.1", "Alternativa (errada se pedir amostra): DP populacional",
     f"=ROUND(_xlfn.STDEV.P({H}),2)", "=DESVPAD.P(Pomar!H2:H5001)",
     "20,7405 g. Só arredondando com 3+ casas se diferencia do amostral (20,74 nos dois com 2 casas)."),
    ("5", "Massa que aparece com maior frequência (moda)",
     f"=_xlfn.MODE.SNGL({H})", "=MODO.ÚNICO(Pomar!H2:H5001)",
     "187,7 g aparece 22 vezes (moda única; o 2º é 178,4 g com 20). Não confundir com mediana (183,5)."),
    ("6", "% de árvores com massa a no máximo 1 DP da média (inclusivo)",
     f"=ROUND(SUMPRODUCT(--(ABS({H}-{MED})<={S}))/COUNT({H})*100,2)",
     "=SOMARPRODUTO(--(ABS(Pomar!H2:H5001-MÉDIA(Pomar!H2:H5001))<=DESVPAD.A(Pomar!H2:H5001)))/CONT.NÚM(Pomar!H2:H5001)",
     "3.690 de 5.000 = 73,80%. Maior que os 68,27% da regra empírica (distribuição com pico mais alto — ver curtose Q9)."),
    ("7", "Nº de árvores com massa ≥ 190 g e < 210 g",
     f'=COUNTIFS({H},">=190",{H},"<210")',
     '=CONT.SES(Pomar!H2:H5001;">=190";Pomar!H2:H5001;"<210")',
     "'Pelo menos' = ≥ ; 'menos de' = < . Resultado 1.348."),
    ("8", "Nº esperado em [190; 210) se fosse Normal(média, DP amostral)",
     f"=ROUND((_xlfn.NORM.DIST(210,{MED},{S},TRUE)-_xlfn.NORM.DIST(190,{MED},{S},TRUE))*COUNT({H}),0)",
     "=(DIST.NORM.N(210;MÉDIA(H);DESVPAD.A(H);VERDADEIRO)-DIST.NORM.N(190;MÉDIA(H);DESVPAD.A(H);VERDADEIRO))*CONT.NÚM(H)",
     "P = 0,27728 → 0,27728 × 5000 = 1.386,4 ≈ 1.386 árvores (observado: 1.348)."),
    ("8.1", "Mesmo valor sem arredondar",
     f"=(_xlfn.NORM.DIST(210,{MED},{S},TRUE)-_xlfn.NORM.DIST(190,{MED},{S},TRUE))*COUNT({H})",
     "(idem, sem ARRED)", "1.386,40."),
    ("9", "Indicador de achatamento / concentração no pico (curtose)",
     f"=ROUND(KURT({H}),4)", "=CURT(Pomar!H2:H5001)",
     "Curtose em EXCESSO amostral (Excel CURT): 2,3200 → leptocúrtica (pico mais alto que a normal, que tem 0)."),
    ("9.1", "Alternativa: curtose 'não-excesso' (normal = 3)",
     f"=ROUND(KURT({H})+3,4)", "=CURT(Pomar!H2:H5001)+3",
     "≈ 5,32. Só se o professor usar a definição em que a normal vale 3 (o Excel não usa)."),
    ("10", "Nº de árvores atípicas (fora de Q1−1,5·IQR e Q3+1,5·IQR)",
     f"=SUMPRODUCT(({H}<{Q1}-1.5*({Q3}-{Q1}))+({H}>{Q3}+1.5*({Q3}-{Q1})))",
     "=SOMARPRODUTO((H<Q1-1,5*(Q3-Q1))+(H>Q3+1,5*(Q3-Q1))) com Q1=QUARTIL.INC(H;1), Q3=QUARTIL.INC(H;3)",
     "Q1=171,2; Q3=195,4; IQR=24,2; limites 134,9 e 231,7 → 158 atípicas. QUARTIL.INC e .EXC dão o mesmo aqui."),
    ("10.1", "Atípicas abaixo do limite inferior (< 134,9 g)",
     f"=COUNTIF({H},\"<\"&({Q1}-1.5*({Q3}-{Q1})))",
     '=CONT.SE(H;"<"&(Q1-1,5*(Q3-Q1)))', "69."),
    ("10.2", "Atípicas acima do limite superior (> 231,7 g)",
     f"=COUNTIF({H},\">\"&({Q3}+1.5*({Q3}-{Q1})))",
     '=CONT.SE(H;">"&(Q3+1,5*(Q3-Q1)))', "89."),
    ("11", "Razão IQR / DP (amplitude dos 50% centrais ÷ oscilação típica)",
     f"=ROUND(({Q3}-{Q1})/{S},4)",
     "=(QUARTIL.INC(H;3)-QUARTIL.INC(H;1))/DESVPAD.A(H)",
     "24,2 / 20,7426 = 1,1667. Na normal seria 1,349 → valor menor indica caudas pesadas (coerente com curtose 2,32)."),
    ("11.1", "Só o IQR (amplitude dos 50% centrais)",
     f"=ROUND({Q3}-{Q1},2)", "=QUARTIL.INC(H;3)-QUARTIL.INC(H;1)", "24,20 g."),
    ("11.2", "Razão com DP populacional",
     f"=ROUND(({Q3}-{Q1})/_xlfn.STDEV.P({H}),4)", "=(Q3-Q1)/DESVPAD.P(H)", "1,1668."),
]

wb = openpyxl.load_workbook(ARQ)
ws = wb["Gabarito"]
existentes = {ws.cell(r, 1).value for r in range(2, ws.max_row + 1)}
for l in linhas:
    if l[0] in existentes:
        continue
    ws.append(list(l))
    for c in ws[ws.max_row]:
        c.alignment = Alignment(wrap_text=True, vertical="top")
wb.save(ARQ)
print("ok", ws.max_row)
