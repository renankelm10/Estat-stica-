"""Grava os resultados calculados num .xlsx sem perder a formatação original.

Por quê: recalcular salvando pelo LibreOffice perde o estilo das tabelas e mexe em
bloqueio/larguras. Aqui o LibreOffice só calcula (numa cópia); os valores são
injetados no XML do arquivo salvo pelo openpyxl, que preserva o original.

Uso: python scripts/injetar_valores.py entrada.xlsx saida.xlsx
"""
import html, re, subprocess, sys, tempfile, zipfile
from pathlib import Path
import openpyxl

ent, sai = Path(sys.argv[1]), Path(sys.argv[2])
tmp = Path(tempfile.mkdtemp())
subprocess.run(["soffice", "--headless", "--calc", "--convert-to", "xlsx:Calc MS Excel 2007 XML",
                "--outdir", str(tmp), str(ent)], check=True, capture_output=True)
vals = openpyxl.load_workbook(tmp / ent.name, data_only=True)
nomes = openpyxl.load_workbook(ent).sheetnames
zin, zout = zipfile.ZipFile(ent), zipfile.ZipFile(sai, "w", zipfile.ZIP_DEFLATED)
for item in zin.infolist():
    data = zin.read(item.filename)
    m = re.match(r"xl/worksheets/sheet(\d+)\.xml$", item.filename)
    if m:
        ws = vals[nomes[int(m.group(1)) - 1]]

        def fix(mo):
            ref, attrs, f = mo.group(1), re.sub(r'\s+t="[^"]*"', "", mo.group(2)), mo.group(3)
            v = ws[ref].value
            if v is None:
                return f'<c r="{ref}"{attrs}>{f}</c>'
            if isinstance(v, bool):
                return f'<c r="{ref}"{attrs} t="b">{f}<v>{int(v)}</v></c>'
            if isinstance(v, (int, float)):
                return f'<c r="{ref}"{attrs}>{f}<v>{v!r}</v></c>'
            return f'<c r="{ref}"{attrs} t="str">{f}<v>{html.escape(str(v), quote=False)}</v></c>'

        data = re.sub(r'<c r="([A-Z]+\d+)"([^>]*)>(<f[^>]*>.*?</f>|<f[^>]*/>)<v></v></c>', fix,
                      data.decode("utf-8")).encode("utf-8")
    zout.writestr(item, data)
zout.close()
print("ok:", sai)
