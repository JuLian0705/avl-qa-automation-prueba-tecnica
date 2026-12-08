import requests
from config.settings import BASE_URL

def test_producto_inexistente():
    # Solicitamos un producto que no existe
    respuesta = requests.get(f"{BASE_URL}/products/9999", timeout=10)

    #validar el codigo de respuesta y el mensaje de error
    assert respuesta.status_code == 404
    assert "not found" in respuesta.json()["message"]
    
