# altamira-analisis-financiero-utp

**Universidad Tecnológica de Panamá (UTP)**  
**Facultad de Ingeniería en Sistemas Computacionales (FISC)**  
**Licenciatura en Gestión y Desarrollo de Software**  
**Asignatura:** 8402 - Administración Financiera  
**Profesor:** ABDUL ROHIM  
**Integrantes:** Diego Viña · Simon Espino · Isalleth Sanchez  

---

## Descripción
Aplicación web en **Python (Flask)** para el **Examen Parcial N° 3 — Caso Industrias Plásticas Altamira, S.A.** (2024–2025). Calcula dinámicamente todos los estados financieros, flujo de efectivo, 13 razones financieras, sistema Du Pont, análisis horizontal/vertical e indicadores complementarios del Punto 7 a partir de las 50 cuentas de 2025 y los datos base de 2023–2024.

## Cómo iniciar el aplicativo paso a paso
1. Entre a la carpeta del proyecto:
   ```bash
   cd altamira-app
   ```
2. Instale las dependencias:
   ```bash
   pip install -r requirements.txt
   ```
3. Ejecute explícitamente con Python (evite ejecutar solo `app.py` en Windows para que no se abra en VS Code):
   ```bash
   python app.py
   ```
4. Abra en su navegador: `http://127.0.0.1:5000`

## Módulos disponibles
- **Dashboard (`/`):** KPIs 2025, semáforo de las 13 razones y validación 2024.
- **1. Captura de datos (`/captura`):** Edición en vivo por pestañas (`Balanza 2025`, `Estados 2024`, `Balance 2023`, `Datos complementarios`) y botón **Restablecer datos del parcial**.
- **2. Estado de resultados (`/resultados`)** y **3. Balance general (`/balance`)**.
- **4. Flujo de efectivo (`/flujo`)** (método indirecto y flujo libre).
- **5. Razones financieras (`/razones`)** (filtro por categoría activa y Du Pont).
- **6. Horizontal y vertical (`/analisis`)** (filtros por Tipo y Estado + gráficos).
- **7. Indicadores complementarios (`/complementarios`)** (Punto 7 completo).
- **Presentación (`/institucional`)** y **Manual de uso (`/manual`)**.

## Documentos generados
- `docs/Informe_Ejecutivo_Altamira.docx`
- `docs/estudio/Guion_Sustentacion_Altamira.docx`
- `docs/estudio/Guia_Estudio_Didactica_Altamira.docx`
- `docs/estudio/Adecuacion_Estudio_Sistema_Altamira.docx`
