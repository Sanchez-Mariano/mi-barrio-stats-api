# Mi Barrio Stats — API

API REST que sirve datos sociodemográficos del Censo 2022 (INDEC) para 9 partidos del GBA Norte. Es el backend de [Mi Barrio Stats](https://mi-barrio-stats.vercel.app).

**API en vivo:** [mi-barrio-stats-api.onrender.com](https://mi-barrio-stats-api.onrender.com)
**Documentación interactiva (Swagger):** [mi-barrio-stats-api.onrender.com/docs](https://mi-barrio-stats-api.onrender.com/docs)
**Frontend:** [Mi-Barrio-Stats](https://github.com/Sanchez-Mariano/Mi-Barrio-Stats)

> **Nota:** la API está en el plan gratuito de Render. Si estuvo inactiva, la primera petición puede tardar entre 30 y 50 segundos en responder mientras el servicio "despierta".

---

## Tecnologías

- [FastAPI](https://fastapi.tiangolo.com/): framework Python para APIs REST
- [Uvicorn](https://www.uvicorn.org/): servidor ASGI
- [Pydantic](https://docs.pydantic.dev/): validación de modelos y datos
- [pytest](https://docs.pytest.org/) + [httpx](https://www.python-httpx.org/): tests
- Desplegada en [Render](https://render.com/)

## Endpoints

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/` | Estado de la API |
| GET | `/partidos` | Lista los 9 partidos del GBA Norte |
| GET | `/partidos/{nombre}` | Datos de un partido (no distingue mayúsculas ni tildes) |

Partidos incluidos: Tigre, San Fernando, San Isidro, Pilar, Escobar, Vicente López, Malvinas Argentinas, San Miguel y José C. Paz.

### Ejemplo: `GET /partidos/Tigre`

```json
{
  "partido": "Tigre",
  "poblacion": 446949,
  "superficie": 393.9,
  "viviendas": 158895,
  "mujeres": 230097,
  "varones": 216852,
  "pob2010": 376381
}
```

### Campos

| Campo | Tipo | Descripción |
|-------|------|-------------|
| `partido` | string | Nombre del partido |
| `poblacion` | int | Población total, Censo 2022 |
| `superficie` | float | Superficie en km² |
| `viviendas` | int | Viviendas particulares |
| `mujeres` | int | Población registrada como mujer al nacer |
| `varones` | int | Población registrada como varón al nacer |
| `pob2010` | int | Población total, Censo 2010 |

### Errores

Si el partido no existe, la API responde `404`:

```json
{ "detail": "Partido no encontrado" }
```

### Ejemplos de uso

```bash
curl https://mi-barrio-stats-api.onrender.com/partidos
curl https://mi-barrio-stats-api.onrender.com/partidos/vicente%20lopez
```

## Decisiones de diseño

- **Una única fuente de verdad:** todos los datos viven en `data/partidos.json`.
- **Validación al iniciar:** cada registro se valida con Pydantic (valores positivos y `mujeres + varones = poblacion`). Si algún dato es inválido, la API no arranca: es preferible a servir datos incorrectos.
- **Búsqueda tolerante:** `/partidos/vicente lopez` y `/partidos/JOSE C. PAZ` funcionan porque los nombres se normalizan (minúsculas y sin tildes).
- **CORS restrictivo:** solo se aceptan peticiones `GET` desde orígenes autorizados.

## Variables de entorno

| Variable | Descripción |
|----------|-------------|
| `ALLOWED_ORIGINS` | Lista separada por comas de orígenes adicionales permitidos para CORS |

Siempre están permitidos `http://localhost:3000`, `https://mi-barrio-stats.vercel.app` y los previews de Vercel con el formato `https://mi-barrio-stats-<rama>-<usuario>.vercel.app`.

Ejemplo:

```bash
ALLOWED_ORIGINS=https://mi-dominio.com,https://otro-dominio.com
```

## Instalación local

Requiere Python 3.10 o superior.

```bash
git clone https://github.com/Sanchez-Mariano/mi-barrio-stats-api.git
cd mi-barrio-stats-api
python -m venv venv
```

Activá el entorno virtual:

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

Instalá las dependencias y levantá el servidor:

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

La API queda disponible en [http://localhost:8000](http://localhost:8000) y la documentación en [http://localhost:8000/docs](http://localhost:8000/docs).

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

La suite cubre: estado de la API, listado, consistencia de género, búsqueda sin tildes ni mayúsculas, error 404 y política de CORS (origen permitido y origen desconocido).

## Despliegue en Render

- **Build Command:** `pip install -r requirements.txt`
- **Start Command:**

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

## Estructura del proyecto

```
.
├── main.py                 # App FastAPI, modelo y endpoints
├── data/
│   └── partidos.json       # Datos del Censo 2022 (fuente de verdad)
├── tests/
│   └── test_api.py
├── requirements.txt
└── requirements-dev.txt
```

## Fuente de datos

INDEC, Censo Nacional de Población, Hogares y Viviendas 2022. Resultados definitivos por partido para la provincia de Buenos Aires.

---

Desarrollado por **Mariano Benjamín Sánchez**