import sys, json
sys.path.insert(0,'.')
from pathlib import Path
from altamira.repositorio import Repositorio
from altamira import analisis, razones, ajustes
repo=Repositorio(Path('data/datos_base.json'),Path('data/datos_actuales.json'))
base=repo.cargar()
def show(nombre, datos):
    A=analisis.construir(datos); r=razones.calcular(A,2025); d=razones.du_pont(A,2025)
    b=A.balances[2025]; f=A.flujos[2025]; e=A.resultados[2025]
    print(nombre)
    print(' dif', round(b['diferencia'],2), 'act', b['total_activos'], 'pas', b['total_pasivos'], 'cap', round(b['total_capital'],2))
    print(' UN', e['utilidad_neta'], 'margen', round(r['margen_utilidad'],4), 'roa', round(r['roa'],4), 'roe', round(r['roe'],4))
    print(' rc', round(r['razon_circulante'],4), 'rap', round(r['razon_rapida'],4), 'deuda', round(r['deuda_activos'],4))
    print(' ppc', round(r['ppc'],4), 'rotcxc', round(r['rotacion_cxc'],4), 'cobert', round(r['rotacion_interes'],4), 'fijo', round(r['cobertura_cargos_fijos'],4))
    print(' cfo', f['total_operacion'], 'fel', f['flujo_libre'], 'caja', b['caja_bancos'])
show('base', base)
show('cxc+200 sin', ajustes.modificar(base,'cxc_comerciales',1295000+200000))
show('cxc+200 vs cxp', ajustes.modificar(base,'cxc_comerciales',1295000+200000,'cxp_proveedores'))
show('int+50 sin', ajustes.modificar(base,'gastos_intereses',214000+50000))
show('int+50 vs caja', ajustes.modificar(base,'gastos_intereses',214000+50000,'caja_bancos'))
show('ventas+500 sin', ajustes.modificar(base,'ventas_brutas',9540000+500000))
show('costo+500 vs cxp', ajustes.modificar(base,'costo_materiales',3910000+500000,'cxp_proveedores'))
