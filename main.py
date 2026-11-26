import json
import os
import unicodedata
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, model_validator

# ── Modelo ────────────────────────────────────────────────────────────────────


class Partido(BaseModel):
    partido: str
    poblacion: int = Field(gt=0)
    superficie: float = Field(gt=0, description="Superficie en km²")
    viviendas: int = Field(gt=0, description="Viviendas particulares")
    mujeres: int = Field(ge=0)
    varones: int = Field(ge=0)
    pob2010: int = Field(gt=0, description="Población del Censo 2010")

    @model_validator(mode="after")
    def _mujeres_mas_varones_igual_poblacion(self):
        # El INDEC publica "sexo registrado al nacer" en una tabla distinta de
        # "población total", así que puede haber una pequeña diferencia (a lo
        # sumo unas pocas decenas de personas) entre ambas fuentes.
        diferencia = abs(self.mujeres + self.varones - self.poblacion)
        if diferencia > 100:
            raise ValueError(
                f"{self.partido}: mujeres + varones difiere de la población total en {diferencia}"
            )
        return self


class Estado(BaseModel):
    mensaje: str


# ── Datos (única fuente de verdad: data/partidos.json) ────────────────────────

DATA_FILE = Path(__file__).parent / "data" / "partidos.json"


def cargar_partidos() -> list[Partido]:
    with DATA_FILE.open(encoding="utf-8") as f:
        # Si algún dato es inválido, la API falla al iniciar (mejor que servir datos rotos)
        return [Partido(**item) for item in json.load(f)]


PARTIDOS = cargar_partidos()


def normalizar(texto: str) -> str:
    """Minúsculas y sin tildes: 'Vicente López' == 'vicente lopez'."""
    sin_tildes = unicodedata.normalize("NFD", texto)
    return "".join(c for c in sin_tildes if unicodedata.category(c) != "Mn").lower().strip()


# ── App ───────────────────────────────────────────────────────────────────────

app = FastAPI(
    title="Mi Barrio Stats API",
    description="Datos sociodemográficos del Censo 2022 (INDEC) para partidos del GBA Norte.",
    version="1.1.0",
)

# Orígenes permitidos. En Render se pueden ampliar con la variable de entorno
# ALLOWED_ORIGINS (lista separada por comas).
ORIGENES = [
    "http://localhost:3000",
    "https://mi-barrio-stats.vercel.app",
]
ORIGENES += [o.strip() for o in os.getenv("ALLOWED_ORIGINS", "").split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ORIGENES,
    # Previews de Vercel (mi-barrio-stats-git-rama-usuario.vercel.app)
    allow_origin_regex=r"https://mi-barrio-stats-[a-z0-9-]+\.vercel\.app",
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/", response_model=Estado)
def root():
    return {"mensaje": "Mi Barrio Stats API funcionando"}


@app.get("/partidos", response_model=list[Partido])
def get_partidos():
    return PARTIDOS


@app.get("/partidos/{nombre}", response_model=Partido)
def get_partido(nombre: str):
    buscado = normalizar(nombre)
    for p in PARTIDOS:
        if normalizar(p.partido) == buscado:
            return p
    raise HTTPException(status_code=404, detail="Partido no encontrado")