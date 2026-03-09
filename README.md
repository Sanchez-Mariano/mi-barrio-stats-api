# Mi Barrio Stats — API

API REST que sirve datos sociodemográficos del Censo 2022 (INDEC) para los partidos del GBA Norte. Backend del proyecto [Mi Barrio Stats](https://mi-barrio-stats.vercel.app).

🔗 **API en vivo:** [mi-barrio-stats-api.onrender.com](https://mi-barrio-stats-api.onrender.com)  
📄 **Documentación interactiva:** [mi-barrio-stats-api.onrender.com/docs](https://mi-barrio-stats-api.onrender.com/docs)

---

## Tecnologías

- [FastAPI](https://fastapi.tiangolo.com/) — framework Python para APIs REST
- [Uvicorn](https://www.uvicorn.org/) — servidor ASGI
- Desplegado en [Render](https://render.com/)

## Endpoints

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/` | Estado de la API |
| GET | `/partidos` | Lista todos los partidos del GBA Norte |
| GET | `/partidos/{nombre}` | Datos de un partido específico |

### Ejemplo de respuesta — `/partidos/Tigre`

```json
{
  "partido": "Tigre",
  "poblacion": 446949,
  "superficie": 304.4,
  "viviendas": 152750,
  "pob2010": 376381
}
```

## Instalación local

```bash
git clone https://github.com/Sanchez-Mariano/mi-barrio-stats-api.git
cd mi-barrio-stats-api
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

La API queda disponible en [http://localhost:8000](http://localhost:8000).

## Fuente de datos

INDEC — Censo Nacional de Población, Hogares y Viviendas 2022. Resultados definitivos por partido para la provincia de Buenos Aires.

---

Desarrollado por **Mariano Benjamín Sánchez**
