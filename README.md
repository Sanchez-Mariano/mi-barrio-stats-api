# Mi Barrio Stats — API

API REST que sirve datos sociodemográficos del Censo 2022 (INDEC) para los 9 partidos del GBA Norte. Backend del proyecto [Mi Barrio Stats](https://mi-barrio-stats.vercel.app).

🔗 **API en vivo:** [mi-barrio-stats-api.onrender.com](https://mi-barrio-stats-api.onrender.com)  
📄 **Documentación interactiva:** [mi-barrio-stats-api.onrender.com/docs](https://mi-barrio-stats-api.onrender.com/docs)

---

## Tecnologías

- [FastAPI](https://fastapi.tiangolo.com/) — framework Python para APIs REST
- [Uvicorn](https://www.uvicorn.org/) — servidor ASGI
- [Pydantic](https://docs.pydantic.dev/) — validación de modelos y datos
- Desplegado en [Render](https://render.com/)

## Endpoints

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/` | Estado de la API (`{"mensaje": "Mi Barrio Stats API funcionando"}`) |
| GET | `/partidos` | Lista los 9 partidos del GBA Norte |
| GET | `/partidos/{nombre}` | Datos de un partido específico (insensible a mayúsculas y tildes) |

### Ejemplo de respuesta — `/partidos/Tigre`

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

## Variables de entorno

* `ALLOWED_ORIGINS`: lista separada por comas de orígenes adicionales permitidos para CORS (además de `http://localhost:3000`, `https://mi-barrio-stats.vercel.app` y los previews `https://mi-barrio-stats-<rama>-<usuario>.vercel.app`).

## Instalación local

```bash
git clone [https://github.com/Sanchez-Mariano/mi-barrio-stats-api.git](https://github.com/Sanchez-Mariano/mi-barrio-stats-api.git)
cd mi-barrio-stats-api
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload

```

La API queda disponible en [http://localhost:8000](http://localhost:8000).

## Despliegue en Render

Comando de inicio (*Start Command*):

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT

```

## Tests

Instalá las dependencias de desarrollo y ejecutá la suite de pruebas con `pytest`:

```bash
pip install -r requirements-dev.txt
pytest

```
## Fuente de datos

INDEC — Censo Nacional de Población, Hogares y Viviendas 2022. Resultados definitivos por partido para la provincia de Buenos Aires (`data/partidos.json`).

---

Desarrollado por **Mariano Benjamín Sánchez**

```

```