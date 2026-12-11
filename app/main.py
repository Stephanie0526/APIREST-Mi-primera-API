from fastapi import FastAPI

app = FastAPI(
    title="API Hola Mundo",
    description="Ejemplo rápido de una API REST con FastAPI.",
    version="1.0.0",
)


@app.get("/")
def hola_mundo() -> dict[str, str]:
    """Endpoint raíz que responde con un saludo simple en formato JSON."""
    return {"mensaje": "¡Hola Mundo desde FastAPI!"}


@app.get("/saludo/{nombre}")
def saludar_persona(nombre: str) -> dict[str, str]:
    """Endpoint con parámetro de ruta para personalizar el saludo."""
    return {"mensaje": f"¡Hola, {nombre}!"}
