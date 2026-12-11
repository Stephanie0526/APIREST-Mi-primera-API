import requests

BASE_URL = "http://127.0.0.1:8080"


def consumir_hola_mundo() -> None:
    """Realiza peticiones GET a la API local y muestra las respuestas."""
    try:
        respuesta = requests.get(f"{BASE_URL}/", timeout=5)
        respuesta.raise_for_status()
        print("GET / ->", respuesta.status_code, respuesta.json())

        saludo = requests.get(f"{BASE_URL}/saludo/Mundo", timeout=5)
        saludo.raise_for_status()
        print("GET /saludo/Mundo ->", saludo.status_code, saludo.json())
    except requests.exceptions.ConnectionError:
        print(
            "No se pudo conectar con la API. "
            "Asegúrate de iniciar primero el servidor con: "
            "python -m uvicorn app.main:app --reload --port 8080"
        )
    except requests.exceptions.RequestException as error:
        print(f"Error al consumir la API: {error}")


if __name__ == "__main__":
    consumir_hola_mundo()