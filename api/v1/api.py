from fastapi import APIRouter
from AlekTours.api.v1.endpoints import reservations, users, hotels, categories, clients
from api.v1.endpoints import categories


api_router=APIRouter()
api_router.include_router(hotels.router, prefix="/hotels",
tags=["Hoteles"])

api_router.include_router(categories.router, prefix="/categories",
tags=["Categorias"])

api_router.include_router(clients.router, prefix="/clients",
tags=["Clientes"])

api_router.include_router(reservations.router, prefix="/reservations",
tags=["Reservas"])

api_router.include_router(users.router, prefix="/users",
tags=["Usuarios"])