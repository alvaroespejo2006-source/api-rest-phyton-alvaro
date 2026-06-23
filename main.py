#1. Importar fast api
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from fastapi.openapi.utils import get_openapi
from starlette.exceptions import HTTPException as StarletteHTTPException
from api.v1.api import api_router 
from core.database import Base, engine

# Crea las tablas declaradas en los modelos si aun no existen.
Base.metadata.create_all(bind=engine)

# Crear la instancia de la aplicacion
app = FastAPI (
    title= "Mi API fgutierrez",
    description= "REST FAST API - ADSO",
    version= "1.0.0",
)




@app.get("/")
async def root():
    """Endpoint raiz que retorna un saludo"""
    return {"message": "¡Hola, FastAPI!"}

# Definir un endpoint con parametros

@app.get("/saludar/{nombre}")
def saludar(nombre: str):
    """Endpoint que saluda a la persona cuyo nombre se proporciona en la ruta"""
    if (nombre=="admin"):
        return {"message": f"Bienvenido al panel Admin!"}
    elif (nombre=="fer"):
        return {"message": f"¡Hola!, {nombre} bienvenida a tu home"}
    else:
        return {"message": f"{nombre}, ¡No tienes acceso!"}


# =========================================================================
# CONFIGURACIÓN PERSONALIZADA DE SWAGGER: Esquema Bearer
# =========================================================================
def custom_openapi():
    """
    Personaliza el esquema OpenAPI para mostrar el botón "Authorize" 
    y aplicar seguridad Bearer a los endpoints protegidos (productos).
    """
    if app.openapi_schema:
        return app.openapi_schema
    
    openapi_schema = get_openapi(
        title="Mi primera API FAST API",
        version="1.0.0",
        description="Primera API con fast API descripción",
        routes=app.routes,
    )
    
    # Agregar definición de esquema de seguridad Bearer
    openapi_schema["components"]["securitySchemes"] = {
        "Bearer": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
            "description": "Pega aquí tu token JWT con el formato: Bearer <token>",
        }
    }
    
    # Aplicar seguridad Bearer SOLO a los endpoints de productos (no a auth)
    for path, path_item in openapi_schema.get("paths", {}).items():
        if "/products" in path:  # Solo endpoints que contienen "/products"
            for method, operation in path_item.items():
                if method in ["get", "post", "put", "delete", "patch"]:
                    if "security" not in operation:
                        operation["security"] = [{"Bearer": []}]
    
    app.openapi_schema = openapi_schema
    return app.openapi_schema


app.openapi = custom_openapi

app.include_router(api_router, prefix="/api/v1")
# Archivo .env
# DB_USER=root
# DB_PASSWORD=
# DB_HOST=localhost
# DB_PORT=3306
# DB_NAME=tienda_db