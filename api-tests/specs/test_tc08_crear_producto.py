import uuid
import requests
from config.settings import BASE_URL

def test_crear_producto():
    #generaremos un nombre unico para el producto
    nuevo_nombre  = {"title": f"Producto {uuid.uuid4()}", "price": 50}

    #enviar el producto a la api
    respuesta = requests.post(f"{BASE_URL}/products/add", json=nuevo_nombre, timeout=10)

    #Validar que se haya creado correctamente el producto
    assert respuesta.status_code == 201
    producto_creado = respuesta.json()
    assert "id" in producto_creado
    assert producto_creado["title"] == nuevo_nombre["title"]
    assert producto_creado["price"] == nuevo_nombre["price"]
