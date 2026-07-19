# Calculadora TCO: Cloud vs On-Premises

MVP para comparar el costo total de propiedad (TCO) de un servicio TI durante 3 a 5 años.

## Ejecución local

### API

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Interfaz

```powershell
cd frontend
npm.cmd install
npm.cmd run dev
```
# Frontend — Calculadora TCO

Interfaz React (Vite) que captura los supuestos, llama a la API FastAPI ya
validada (`/api/v1/analyses/calculate`) y muestra los indicadores y gráficos
del TCO Cloud vs On-Premises.

## Instalación

```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```

Con el backend corriendo en `http://127.0.0.1:8000` (según tu captura de
Swagger), la app queda disponible en `http://localhost:5173`.

## Puntos a verificar contra tu backend real

Como no tuve acceso a `app/schemas/analysis.py`, construí el payload de
request y la lectura del arreglo anual con supuestos razonables. Antes de
integrar, revisa dos archivos:

1. **`src/services/tcoApi.js`** — el bloque de comentarios documenta la forma
   exacta del payload que se envía (`scenario`, `assumptions`, `on_prem`,
   `cloud`). Ajusta los nombres de campo si tu `Pydantic schema` usa otros.
2. **`src/components/TcoCharts.jsx`** — la función `resolveYearlyArray`
   busca el arreglo por año bajo varias claves posibles (`years`,
   `yearly_breakdown`, `by_year`, `annual_breakdown`) porque el screenshot no
   mostraba el inicio del JSON. Confirma la clave real y, si quieres,
   simplifica esa función a un acceso directo.

Los nombres de los campos de **salida** (`total_on_prem`, `total_cloud`,
`npv_on_prem`, `npv_cloud`, `net_savings`, `roi_percent`, `break_even_year`,
`cost_per_service_on_prem`, `cost_per_service_cloud`, `recommendation`) sí
están tomados literalmente de tu captura de Swagger, así que `SummaryCards.jsx`
no debería necesitar cambios ahí.

## Exportar reporte

El botón "Exportar reporte (JSON)" descarga el resultado crudo de la API.
Si luego quieres un PDF/Excel formal, se puede añadir con `jspdf` o
`exceljs` sin tocar el resto de la estructura.