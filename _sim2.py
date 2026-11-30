import sys
sys.path.insert(0,'.')
from pathlib import Path
from altamira.repositorio import Repositorio
from altamira import analisis, razones, ajustes
base=Repositorio(Path('data/datos_base.json'),Path('data/datos_actuales.json')).cargar()
def show(nombre, datos):
    A=analisis.construir(datos); r=razones.calcular(A,2025)
    b=A.balances[2025]; f=A.flujos[2025]; e=A.resultados[2025]
    print(nombre, 'dif', round(b['diferencia'],2), 'act', b['total_activos'], 'rc', round(r['razon_circulante'],4), 'rap', round(r['razon_rapida'],4), 'deuda', round(r['deuda_activos'],4), 'ppc', round(r['ppc'],4), 'rot', round(r['rotacion_cxc'],4), 'roa', round(r['roa'],4), 'cfo', f['total_operacion'], 'fel', f['flujo_libre'])
show('cxc +200 sin', ajustes.modificar(base,'cxc_comerciales',1535000))
show('cxc +200 cxp', ajustes.modificar(base,'cxc_comerciales',1535000,'cxp_proveedores'))
