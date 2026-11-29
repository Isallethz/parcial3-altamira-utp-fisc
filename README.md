# Sistema de Análisis Financiero — Industrias Plásticas Altamira, S.A.

**Universidad Tecnológica de Panamá (UTP)**  
**Facultad de Ingeniería en Sistemas Computacionales (FISC)**  
**Licenciatura en Gestión y Desarrollo de Software**  
**Asignatura:** 8402 - Administración Financiera  
**Profesor:** ABDUL ROHIM  
**Integrantes:** Diego Viña · Simon Espino · Isalleth Sanchez  

---

## Descripción del Proyecto
Aplicación web desarrollada en **Python (Flask)** para el **Examen Parcial N° 3 (Caso Industrias Plásticas Altamira, S.A.)**. Procesa dinámicamente las 50 cuentas de la balanza de comprobación de 2025, los estados financieros de 2024 y el balance de 2023, generando todos los análisis exigidos sin valores quemados.

![Dashboard y Menú Principal](docs/img/menu-principal.png)

## Módulos Implementados
1. **Dashboard Ejecutivo (`/`):** Resumen 2025, semáforo de las 13 razones, KPIs clave y prueba de validación contra 2024.
2. **1. Captura de datos (`/captura`):** Edición en vivo de las 50 cuentas de 2025, estados 2023–2024 y parámetros, con validación `Activos = Pasivos + Capital` y botón **Restablecer datos del parcial**.
3. **2. Estado de resultados (`/resultados`):** Ventas netas, costo de ventas, utilidad bruta, UAII, ISR (25%), utilidad neta y UPA.
4. **3. Balance general (`/balance`):** Comparativo 2024–2025 y conciliación automática de utilidades retenidas.
5. **4. Flujo de efectivo (`/flujo`):** Método indirecto y cálculo de flujo de efectivo libre.
6. **5. Razones financieras (`/razones`):** 13 razones filtrables por categoría activa (`Rentabilidad`, `Utilización de activos`, `Liquidez`, `Utilización de deudas`, `Sistema Du Pont` y `Ver todas`).
7. **6. Horizontal y vertical (`/analisis`):** Filtros por Tipo (`Horizontal`, `Vertical`, `Ambos`) y Estado (`Estado de Resultados`, `Balance General`, `Ambos`) + gráficos Chart.js.
8. **7. Indicadores complementarios (`/complementarios`):** Escudo fiscal, costo después de impuestos, valor en libros por acción, conciliación de ventas por producto, utilidad vs. flujo, Du Pont descompuesto y costo de la política de crédito.
9. **Presentación institucional (`/institucional`)** y **Manual de uso (`/manual`)**.

## Instalación y Ejecución
```bash
pip install -r requirements.txt
python app.py
```
Abrir en el navegador: `http://127.0.0.1:5000`

## Documentos del Entregable
- `docs/Informe_Ejecutivo_Altamira.docx` — Diagnóstico integral 2024–2025 y respuestas detalladas.
- `Manual_Uso_Altamira.docx` — Guía rápida de uso.
- `Pruebas_Modulos_Altamira.pdf` — Reporte consolidado de pruebas.
