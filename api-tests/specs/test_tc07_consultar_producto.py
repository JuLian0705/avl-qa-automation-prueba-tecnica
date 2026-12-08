import json
import requests
from pathlib import Path
from jsonschema import validate
from config.settings import BASE_URL


RUTA_SCHEMA = Path(__file__).parent.parent / "schemas" / "producto.json"

def test_consultar_producto():
    #pedir la consulta del producto 
    respuesta = requests.get(f"{BASE_URL}/products/1", timeout=10)
    #validar la respuesta dentro de la cabezera
    assert respuesta.status_code == 200
    assert "application/json" in respuesta.headers["Content-Type"]

    #validar que responda en 1.5 segundos
    assert respuesta.elapsed.total_seconds() < 1.5

    #validar el schema de la respuesta
    producto = respuesta.json()
    schema = json.loads(RUTA_SCHEMA.read_text(encoding="utf-8"))
    validate(instance=producto, schema=schema)

    # Validar que sea el producto que pedimos
    assert producto["id"] == 1