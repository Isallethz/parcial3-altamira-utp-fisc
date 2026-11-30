import json
from altamira import analisis, razones, complementarios as comp
from altamira.repositorio import Repositorio
from pathlib import Path
from altamira import presentacion
raiz=Path('.').resolve()
repo=Repositorio(raiz/'data/datos_base.json', raiz/'data/datos_actuales.json')
a=analisis.construir(repo.cargar())
out={}
for y in (2023,2024,2025):
    out[f'er{y}']=a.resultados.get(y)
    out[f'bg{y}']=a.balances.get(y)
    out[f'flujo{y}']=a.flujos.get(y)
out['razones2024']=razones.calcular(a,2024)
out['razones2025']=razones.calcular(a,2025)
out['tabla']=razones.tabla(a)
out['dupont']={y:razones.du_pont(a,y) for y in (2024,2025)}
out['comentarios']=razones.comentarios(a)
out['conciliacion']=a.conciliacion_ur
out['escudo']=comp.escudo_fiscal(a)
out['costo']=comp.costo_despues_impuestos(a)
out['acciones']=comp.valor_por_accion(a)
out['ventasprod']=comp.ventas_por_producto(a)
out['calidad']=comp.utilidad_vs_flujo(a)
out['dupontdesc']=comp.du_pont_descompuesto(a)
out['credito']=comp.politica_credito(a)
Path('..').joinpath('_datos_calc.json').write_text(json.dumps(out,ensure_ascii=False,indent=2,default=str),encoding='utf-8')
print(json.dumps(out,ensure_ascii=False,indent=2,default=str))
