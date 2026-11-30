import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

NEGRO = RGBColor(0x00, 0x00, 0x00)
d = Document()
s = d.styles['Normal']
s.font.name = 'Calibri'
s.font.size = Pt(10.5)
s.font.color.rgb = NEGRO

def add_p(txt='', size=10.5, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT, sa=5):
    p = d.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(sa)
    r = p.add_run(txt)
    r.font.name = 'Calibri'
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = NEGRO
    return p

add_p('ADECUACIÓN EDUCATIVA COMPLETA — CASO ALTAMIRA, S.A.', 18, True, WD_ALIGN_PARAGRAPH.CENTER, 4)
add_p('Aprende desde cero: Finanzas del Parcial N° 3 + Cómo funciona tu app (altamira-app)', 12, True, WD_ALIGN_PARAGRAPH.CENTER, 12)

p_img = d.add_paragraph(); p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_img.add_run().add_picture('altamira-app/static/img/logo-utp.png', width=Inches(1.0))
p_img.add_run().add_text('   ')
p_img.add_run().add_picture('altamira-app/static/img/logo-fisc.png', width=Inches(1.0))

add_p('BLOQUE 1: ¿Qué es el Caso Altamira y qué pasó entre 2024 y 2025?', 14, True, sa=6)
add_p('Imagina una fábrica de plásticos (garrafones de 5 galones y cubetas industriales) que vende todo a crédito. En 2024 le fue muy bien. En 2025 vendió más (+8.58%), pero pasaron tres cosas: (1) subió el precio de la resina (su materia prima), (2) pidió préstamos al banco para comprar maquinaria nueva, y (3) dio más días de crédito a sus clientes para vender más. El banco ahora quiere saber si es seguro renovarle la línea de crédito.')

add_p('BLOQUE 2: Los Estados Financieros Básicos (Capítulo 2)', 14, True, sa=6)
add_p('1. Estado de Resultados (La película del año):', 11.5, True)
add_p('Mide cuánto vendiste, cuánto gastaste y cuánto ganaste en un año. Fórmula clave: Ventas Netas - Costo de Ventas = Utilidad Bruta - Gastos Operativos = UAII (Utilidad de Operación) - Intereses/Otros = UAI - ISR (25%) = Utilidad Neta. En Altamira 2025: Ventas Netas US$9,311,000 -> Utilidad Neta US$208,500 (en 2024 fue US$458,250). UPA = 208,500 / 200,000 acciones = US$1.04.')
add_p('2. Balance General (La foto al 31 de diciembre):', 11.5, True)
add_p('Regla de oro: Activos = Pasivos + Capital Contable. Si no son iguales, el balance está descuadrado. En Altamira 2025: Total Activos = US$7,793,750 = Pasivos (US$4,292,000) + Capital (US$3,501,750).')

add_p('BLOQUE 3: Flujo de Efectivo y Flujo de Efectivo Libre (FEL)', 14, True, sa=6)
add_p('Analogía: Tener utilidades en papel no es lo mismo que tener efectivo en la cuenta bancaria. El Flujo de Operación parte de la Utilidad Neta (US$208,500), suma gastos que no sacaron efectivo (Depreciación US$382,000 + Amortización US$44,000 = US$426,000) y resta el efectivo atrapado en Inventarios (-US$285,000) y Cuentas por Cobrar (-US$267,000). Resultado 2025: US$194,500.')
add_p('Flujo de Efectivo Libre (FEL): Flujo Operación (194,500) - Compra Maquinaria (775,000) - Dividendos Pagados (89,000) = -US$669,500. Significado: Altamira no generó caja suficiente para pagar maquinaria y dividendos sin endeudarse.')

add_p('BLOQUE 4: Las 13 Razones Financieras y el Sistema Du Pont (Capítulo 3)', 14, True, sa=6)
add_p('• Rentabilidad: Margen (2.24% vs 4.5% ind.), ROA (2.68% vs 5.5%), ROE (5.95% vs 11.5%). Todas en alerta roja.')
add_p('• Utilización de Activos: Rotación CxC (7.19x vs 8.0x), PPC (50.07 días vs 45 días ind. -> cobramos lento), Rotación Inventarios (6.47x), Activos Fijos (2.26x), Activos Totales (1.19x).')
add_p('• Liquidez: Razón Circulante (1.69x vs 1.9x), Razón Rápida (0.93x vs 1.1x -> sin inventarios no cubrimos deudas a corto plazo).')
add_p('• Deudas y Cobertura: Deuda/Activos (55.07% vs 50%), Rotación Interés Ganado (2.42x vs 4.5x), Cobertura Cargos Fijos (1.82x vs 3.0x).')
add_p('• Sistema Du Pont: ROE = Margen x Rotación / (1 - Deuda/Activos). La caída del ROE (-7.62 pp) se explica casi toda por la caída del margen (-7.89 pp).')

add_p('BLOQUE 5: Cómo funciona tu aplicación (altamira-app) paso a paso', 14, True, sa=6)
add_p('Tu app está construida en Python con Flask. Al abrir http://127.0.0.1:5000 ves el Dashboard (/) con el resumen y semáforo. A la izquierda tienes el menú único: 1. Captura de datos (/captura) donde puedes cambiar cualquier número y ver cómo todo se recalcula solo; 2 a 7 muestran cada análisis; y en la barra superior tienes el botón "Restablecer datos del parcial" para volver al escenario exacto del PDF cuando quieras.')

add_p('BLOQUE 6: Mini-Preguntas de Autoevaluación', 14, True, sa=6)
add_p('1. Si subo Cuentas por Cobrar sin tocar otra cuenta, ¿qué pasa? R: Se descuadra el Balance y sube el PPC.')
add_p('2. ¿Por qué Altamira tuvo utilidad positiva (US$208,500) pero flujo libre negativo (-US$669,500)? R: Por la compra de maquinaria (US$775,000) y el efectivo atrapado en inventarios y clientes.')
add_p('3. ¿Cuánto efectivo quedó inmovilizado por dar más de 45 días de crédito? R: (50.07 - 45) x (9,311,000 / 360) = US$131,125.')

d.save('altamira-app/docs/estudio/Adecuacion_Estudio_Sistema_Altamira.docx')
print('Adecuacion_Estudio_Sistema_Altamira.docx generado.')
