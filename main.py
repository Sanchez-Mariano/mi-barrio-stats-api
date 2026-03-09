from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Permite que el frontend Next.js se comunique con la API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

partidos = [
    { "partido": "Tigre",         "poblacion": 446949, "superficie": 304.4, "viviendas": 152750, "pob2010": 376381 },
    { "partido": "San Fernando",  "poblacion": 171616, "superficie": 877.1, "viviendas": 58900,  "pob2010": 163470 },
    { "partido": "San Isidro",    "poblacion": 297282, "superficie": 51.4,  "viviendas": 110000, "pob2010": 291505 },
    { "partido": "Pilar",         "poblacion": 394754, "superficie": 383.0, "viviendas": 130000, "pob2010": 299077 },
    { "partido": "Escobar",       "poblacion": 256200, "superficie": 332.0, "viviendas": 86000,  "pob2010": 213619 },
    { "partido": "Vicente López", "poblacion": 282281, "superficie": 33.8,  "viviendas": 116000, "pob2010": 269420 },
]

@app.get("/")
def root():
    return { "mensaje": "Mi Barrio Stats API funcionando" }

@app.get("/partidos")
def get_partidos():
    return partidos

@app.get("/partidos/{nombre}")
def get_partido(nombre: str):
    resultado = [p for p in partidos if p["partido"].lower() == nombre.lower()]
    if not resultado:
        return { "error": "Partido no encontrado" }
    return resultado[0]