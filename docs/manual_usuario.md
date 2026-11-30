# Manual de Uso — Industrias Plásticas Altamira, S.A.

## 1. Inicio Rápido
1. Abra una terminal dentro de la carpeta del proyecto (`altamira-app`).
2. Instale las dependencias: `pip install -r requirements.txt`
3. Ejecute el servidor con `python app.py` (no haga doble clic en `app.py` para evitar que se abra en el editor).
4. Abra `http://127.0.0.1:5000` en su navegador.

## 2. Módulos del Sistema
- **Dashboard (`/`):** Resumen ejecutivo 2025, semáforo de las 13 razones y validación contra 2024.
- **1. Captura de datos (`/captura`):** Edición en vivo de las 50 cuentas de 2025, estados 2023–2024 y parámetros. Use el botón **Restablecer datos del parcial** en la barra superior para volver al escenario exacto del PDF.
- **2. Estado de resultados (`/resultados`)** y **3. Balance general (`/balance`):** Estados comparativos 2024–2025 y conciliación de utilidades retenidas.
- **4. Flujo de efectivo (`/flujo`):** Método indirecto y flujo de efectivo libre.
- **5. Razones financieras (`/razones`):** Filtro por categoría activa y Sistema Du Pont.
- **6. Horizontal y vertical (`/analisis`):** Filtros por Tipo y Estado con gráficos interactivos.
- **7. Indicadores complementarios (`/complementarios`):** Los 7 sub-puntos del Punto 7 del parcial.
- **Presentación (`/institucional`):** Portada UTP / FISC del equipo.
