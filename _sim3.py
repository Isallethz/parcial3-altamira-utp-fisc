import sys
sys.path.insert(0,'.')
from pathlib import Path
from altamira.repositorio import Repositorio
from altamira import analisis, razones, ajustes
base=Repositorio(Path('data/datos_base.json'),Path('data/datos_actuales.json')).cargar()
def show(nombre, datos):
    A=analisis.construir(datos); r=razones.calcular(A,2025); b=A.balances[2025]; f=A.flujos[2025]; e=A.resultados[2025]
    print(f"{nombre}: dif {b['diferencia']:.0f} UN {e['utilidad_neta']:.0f} margen {r['margen_utilidad']:.2f} roa {r['roa']:.2f} roe {r['roe']:.2f} rc {r['razon_circulante']:.3f} rap {r['razon_rapida']:.3f} deuda {r['deuda_activos']:.2f} rotinv {r['rotacion_inventario']:.2f} rotaf {r['rotacion_activos_fijos']:.2f} cfo {f['total_operacion']:.0f} fel {f['flujo_libre']:.0f}")
show('inv+200 cxp', ajustes.modificar(base,'inv_terminados',935000,'cxp_proveedores'))
show('deudaLP+500 caja', ajustes.modificar(base,'prestamo_lp',2100000,'caja_bancos'))
show('div+100 caja', ajustes.modificar(base,'dividendos_por_pagar',140000,'caja_bancos'))
show('af+500 caja', ajustes.modificar(base,'maquinaria_equipo',3980000,'caja_bancos'))
show('ventas+500 cxc', ajustes.modificar(base,'ventas_brutas',10040000,'cxc_comerciales'))
