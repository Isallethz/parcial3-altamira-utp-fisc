from pypdf import PdfReader
from pathlib import Path
for p in [Path('../Pruebas_Modulos_Altamira.pdf')]:
    print('===',p)
    r=PdfReader(str(p))
    for i,page in enumerate(r.pages):
        t=page.extract_text() or ''
        print(f'--PAGE {i+1}--')
        print(t)
