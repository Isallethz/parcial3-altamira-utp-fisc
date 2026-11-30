from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

NEGRO = RGBColor(0x00, 0x00, 0x00)

def cfg(doc):
    s = doc.styles['Normal']
    s.font.name = 'Calibri'
    s.font.size = Pt(10.5)
    s.font.color.rgb = NEGRO

def add_p(doc, txt='', size=10.5, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT, sa=5):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(sa)
    r = p.add_run(txt)
    r.font.name = 'Calibri'
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = NEGRO
    return p

# 1. Guion_Sustentacion_Altamira.docx
g = Document(); cfg(g)
add_p(g, 'GUION DE SUSTENTACIÓN — EXAMEN PARCIAL N° 3', 18, True, WD_ALIGN_PARAGRAPH.CENTER, 4)
add_p(g, 'Caso Industrias Plásticas Altamira, S.A. | UTP - FISC | Prof. ABDUL ROHIM', 12, True, WD_ALIGN_PARAGRAPH.CENTER, 14)

add_p(g, 'TURNO 1: DIEGO VIÑA (Introducción, Contexto, Captura, ER y Balance)', 13, True, sa=6)
add_p(g, 'Qué mostrar en pantalla: Abrir /institucional (Presentación UTP/FISC), luego ir al Dashboard (/), entrar a 1. Captura de datos (/captura), 2. Estado de resultados (/resultados) y 3. Balance general (/balance).', 10.5, True)
add_p(g, 'Qué decir: "Buenos días profesor Abdul Rohim y compañeros. Somos estudiantes de la Licenciatura en Gestión y Desarrollo de Software de la FISC-UTP. Presentamos el sistema de análisis financiero para Industrias Plásticas Altamira, S.A., desarrollado en Python con Flask. En 2024 Altamira tuvo un año sólido con utilidad neta de US$458,250, pero en 2025, aunque sus ventas netas crecieron +8.58% hasta US$9,311,000, enfrentó el alza en el precio de la resina, compra de maquinaria con deuda y relajación de su política de crédito. Como ven en Captura de datos, el sistema recibe las 50 cuentas de 2025 y valida automáticamente que Activos = Pasivos + Capital (US$7,793,750). En el Estado de Resultados vemos que la utilidad neta cayó a US$208,500 (UPA de US$1.04) y en el Balance General se concilian automáticamente las utilidades retenidas a US$2,101,750."', 10.5)
add_p(g, 'Posibles preguntas del profesor:', 10.5, True)
add_p(g, '• ¿Qué pasa si modifico Cuentas por cobrar en vivo? -> Se descuadra el balance si no hay contrapartida, y cambia inmediatamente el Periodo Promedio de Cobranza y la Rotación de CxC.', 10.5)
add_p(g, '• ¿Cómo se concilian las utilidades retenidas? -> Saldo 2024 (US$1,976,250) + Utilidad Neta 2025 (US$208,500) - Dividendos decretados (US$83,000) = US$2,101,750.', 10.5)

add_p(g, 'TURNO 2: SIMON ESPINO (Flujo de Efectivo y Análisis Horizontal/Vertical)', 13, True, sa=6)
add_p(g, 'Qué mostrar en pantalla: Abrir 4. Flujo de efectivo (/flujo) y 6. Horizontal y vertical (/analisis) usando los filtros Tipo y Estado.', 10.5, True)
add_p(g, 'Qué decir: "Gracias Diego. En el módulo 4 presentamos el Estado de Flujo de Efectivo por método indirecto. Aunque Altamira reportó utilidad neta de US$208,500, su flujo neto de operación cayó de US$734,250 en 2024 a solo US$194,500 en 2025. ¿Por qué? Porque el aumento en inventarios (-US$285,000) y en cuentas por cobrar (-US$267,000) absorbió US$552,000 de efectivo. Además, invertimos US$775,000 en maquinaria y pagamos US$89,000 en dividendos, lo que dejó un flujo de efectivo libre negativo de -US$669,500, cubierto con nuevos préstamos bancarios. En el módulo 6 (Análisis Horizontal y Vertical) observamos que el costo de materiales subió +13.99% y los intereses +29.70%, reduciendo el margen neto vertical de 5.34% a 2.24%."', 10.5)
add_p(g, 'Posibles preguntas del profesor:', 10.5, True)
add_p(g, '• ¿Dónde va la compra de maquinaria y dónde van los préstamos? -> Maquinaria en Actividades de Inversión (-US$775,000) y préstamos en Actividades de Financiamiento.', 10.5)

add_p(g, 'TURNO 3: ISALLETH SANCHEZ (13 Razones, Du Pont, Punto 7 y Cierre Bancario)', 13, True, sa=6)
add_p(g, 'Qué mostrar en pantalla: Abrir 5. Razones financieras (/razones) navegando por las categorías (Rentabilidad, Liquidez, Du Pont) y 7. Indicadores complementarios (/complementarios).', 10.5, True)
add_p(g, 'Qué decir: "Gracias Simon. En el módulo 5 evaluamos las 13 razones frente a la industria. La categoría más golpeada fue Rentabilidad: el ROE cayó de 13.57% a 5.95%. Con el sistema Du Pont descompuesto comprobamos que esta caída de -7.62 puntos porcentuales se debe principalmente a la operación (efecto margen -7.89 pp), no al financiamiento (+0.42 pp). En el módulo 7 vemos el escudo fiscal de la depreciación y amortización (US$106,500) y el costo de relajar la política de crédito: nuestro PPC subió a 50.07 días frente a 45 días de la industria, inmovilizando US$131,125 en cuentas por cobrar. Como conclusión al banco: recomendamos renovar la línea de crédito de forma condicionada, exigiendo reducir el PPC a <=45 días, frenar nueva deuda y suspender dividendos hasta recuperar cobertura. Muchas gracias."', 10.5)
add_p(g, 'Posibles preguntas del profesor:', 10.5, True)
add_p(g, '• ¿La utilidad de 2025 es de alta o baja calidad? -> Baja calidad: incluye US$38,000 de pérdidas extraordinarias, PPC de 50.07 días y razón rápida de 0.93x (<1.1x industria).', 10.5)

g.save('altamira-app/docs/estudio/Guion_Sustentacion_Altamira.docx')

# 2. Guia_Estudio_Didactica_Altamira.docx
e = Document(); cfg(e)
add_p(e, 'GUÍA DIDÁCTICA DE ESTUDIO — CASO ALTAMIRA, S.A.', 18, True, WD_ALIGN_PARAGRAPH.CENTER, 4)
add_p(e, 'Fórmulas, Cálculos Paso a Paso e Interpretación (Capítulos 2 y 3)', 12, True, WD_ALIGN_PARAGRAPH.CENTER, 10)
import os
p_img = e.add_paragraph(); p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
if os.path.exists('altamira-app/docs/img/menu-principal.png'):
    p_img.add_run().add_picture('altamira-app/docs/img/menu-principal.png', width=Inches(5.5))
    add_p(e, 'Captura real de la aplicación altamira-app.', 9.5, False, WD_ALIGN_PARAGRAPH.CENTER, 12)
else:
    p_img.add_run().add_picture('altamira-app/static/img/logo-utp.png', width=Inches(1.1))
    p_img.add_run().add_text('   ')
    p_img.add_run().add_picture('altamira-app/static/img/logo-fisc.png', width=Inches(1.1))

add_p(e, '1. Estado de Resultados y Flujo de Efectivo (Capítulo 2)', 14, True, sa=6)
add_p(e, '• Utilidad Neta y UPA: ¿Qué mide? Ganancia final por acción. Fórmula: (UAI - ISR 25%) / 200,000 acciones. Altamira 2025: (278,000 - 69,500) / 200,000 = US$208,500 (US$1.04/acción).', 10.5)
add_p(e, '• Flujo de Efectivo Libre (FEL): ¿Qué mide? Efectivo disponible tras operar, invertir en activos fijos y pagar dividendos. Fórmula: Flujo Operación - Compra AF - Dividendos Pagados. Altamira 2025: 194,500 - 775,000 - 89,000 = -US$669,500.', 10.5)

add_p(e, '2. Las 13 Razones Financieras (Capítulo 3)', 14, True, sa=6)
add_p(e, '• Rentabilidad: Margen = UN / Ventas Netas (2025: 208,500 / 9,311,000 = 2.24% vs 4.5% ind.). ROA = UN / Activos (2.68% vs 5.5%). ROE = UN / Capital (5.95% vs 11.5%).', 10.5)
add_p(e, '• Utilización de Activos: Rotación CxC = Ventas Netas / CxC Netas (9,311,000 / 1,295,000 = 7.19x). PPC = CxC Netas / (Ventas Netas / 360) = 50.07 días (vs 45 días ind.). Rotación Inventarios = 9,311,000 / 1,440,000 = 6.47x. Rotación AF = 2.26x. Rotación AT = 1.19x.', 10.5)
add_p(e, '• Liquidez: Razón Circulante = AC / PC (3,204,750 / 1,892,000 = 1.69x vs 1.9x). Razón Rápida = (AC - Inv) / PC = 0.93x (vs 1.1x).', 10.5)
add_p(e, '• Deudas y Cobertura: Deuda/Activos = 4,292,000 / 7,793,750 = 55.07% (vs 50%). Rotación Interés Ganado = 518,000 / 214,000 = 2.42x (vs 4.5x). Cobertura Cargos Fijos = (518,000+156,000)/(214,000+156,000) = 1.82x (vs 3.0x).', 10.5)

add_p(e, '3. Trucos Rápidos para la Sustentación', 14, True, sa=6)
add_p(e, '• Rotación CxC vs. PPC: Si la rotación baja, los días de cobranza (PPC) suben (son inversos: 360 / 7.19 = 50.07 días).', 10.5)
add_p(e, '• Utilidad Neta vs. Flujo Operativo: La utilidad es contable; el flujo operativo es caja real. En 2025 la caja cayó porque inventarios y CxC crecieron.', 10.5)
add_p(e, '• Escudo Fiscal: (Depreciación 382,000 + Amortización 44,000) x 25% = US$106,500 de ahorro en impuestos.', 10.5)
add_p(e, '• Efectivo inmovilizado en CxC: (50.07 - 45) x (9,311,000 / 360) = US$131,125.', 10.5)

e.save('altamira-app/docs/estudio/Guia_Estudio_Didactica_Altamira.docx')
print('Documentos generados correctamente.')
