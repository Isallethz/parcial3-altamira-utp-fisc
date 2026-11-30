import json
from pathlib import Path
b=json.loads(Path('data/datos_base.json').read_text(encoding='utf-8'))
a=json.loads(Path('data/datos_actuales.json').read_text(encoding='utf-8'))
for k in b['balanza_2025']:
    if b['balanza_2025'][k]!=a['balanza_2025'][k]: print('DIFF',k,b['balanza_2025'][k],a['balanza_2025'][k])
