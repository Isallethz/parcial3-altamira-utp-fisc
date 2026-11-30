import json
from pathlib import Path
d=json.loads(Path('..').joinpath('_datos_calc.json').read_text(encoding='utf-8'))
def pct(a,b): return (b-a)/abs(a)*100
pairs=[('ventas_netas','er'),('costo_ventas','er'),('utilidad_bruta','er'),('total_gastos_operacion','er'),('uaii','er'),('uai','er'),('utilidad_neta','er'),('gastos_intereses','er'),('costo_materiales','er'),('total_activos','bg'),('caja_bancos','bg'),('cxc_netas','bg'),('inventarios','bg'),('total_pasivos','bg'),('total_capital','bg')]
for k,g in pairs:
    print(k, d[f'{g}2024'][k], d[f'{g}2025'][k], round(pct(d[f'{g}2024'][k],d[f'{g}2025'][k]),2))
print('FEL', d['flujo2024']['flujo_libre'], d['flujo2025']['flujo_libre'])
print('CFO', d['flujo2024']['total_operacion'], d['flujo2025']['total_operacion'])
print('ISR', d['er2024']['isr'], d['er2025']['isr'])
print('UPA', d['er2024']['upa'], d['er2025']['upa'])
print('dividendos', 183000,83000)
print('total gastos op delta', d['er2025']['total_gastos_operacion']-d['er2024']['total_gastos_operacion'])
