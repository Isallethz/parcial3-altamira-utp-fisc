from docx import Document
from pathlib import Path
for p in [Path('../Informe_Ejecutivo_Altamira.docx'), Path('docs/Informe_Ejecutivo_Altamira.docx')]:
    print('===',p)
    try:
        d=Document(p)
        for par in d.paragraphs:
            if par.text.strip(): print(par.text)
        for t in d.tables:
            for row in t.rows:
                print(' | '.join(c.text.strip() for c in row.cells))
    except Exception as e: print(e)
