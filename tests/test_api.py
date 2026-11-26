from fastapi.testclient import TestClient

from main import PARTIDOS, app

client = TestClient(app)


def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert "funcionando" in r.json()["mensaje"]


def test_lista_de_partidos():
    r = client.get("/partidos")
    assert r.status_code == 200
    assert len(r.json()) == len(PARTIDOS) == 9


def test_cada_partido_tiene_genero_consistente():
    for p in client.get("/partidos").json():
        assert p["mujeres"] + p["varones"] == p["poblacion"]


def test_partido_existente():
    r = client.get("/partidos/Tigre")
    assert r.status_code == 200
    assert r.json()["partido"] == "Tigre"


def test_busqueda_ignora_mayusculas_y_tildes():
    assert client.get("/partidos/vicente%20lopez").json()["partido"] == "Vicente López"
    assert client.get("/partidos/JOSE%20C.%20PAZ").json()["partido"] == "José C. Paz"


def test_partido_inexistente_devuelve_404():
    r = client.get("/partidos/Narnia")
    assert r.status_code == 404
    assert r.json()["detail"] == "Partido no encontrado"


def test_cors_permite_el_frontend_de_produccion():
    r = client.get("/partidos", headers={"Origin": "https://mi-barrio-stats.vercel.app"})
    assert r.headers["access-control-allow-origin"] == "https://mi-barrio-stats.vercel.app"


def test_cors_rechaza_origenes_desconocidos():
    r = client.get("/partidos", headers={"Origin": "https://sitio-malicioso.com"})
    assert "access-control-allow-origin" not in r.headers