import requests
from config.settings import API_USERNAME, BASE_URL

def test_login_clave_incorrecta():
    # usarios con clave incorrecta
    datos_login = {"username": API_USERNAME, "password": "clave_incorrecta"}
    respuestas = requests.post(f"{BASE_URL}/auth/login", json=datos_login, timeout=10)

    # Validar que no deje entrar 
    assert respuestas.status_code == 400
    assert "Invalid credentials" in respuestas.json()["message"]
    assert "accessToken" not in respuestas.json()