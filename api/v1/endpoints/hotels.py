from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

# Importamos la infraestructura
from core.database import get_db
from schemas.hotel import (
    HotelCreate,
    HotelDeleteResponse,
    HotelItemResponse,
    HotelListResponse,
    HotelUpdate,
)
from service.hotels import HotelService

router = APIRouter()

#Consulta general
@router.get("/", response_model=HotelListResponse)
async def obtener_hoteles(db: Session = Depends(get_db)):
    """
    Llama al servicio para obtener la lista completa de hoteles.
    """
    service = HotelService(db)
    hoteles = service.get_all()
    return {
        "success": True,
        "message": "Hoteles obtenidos correctamente",
        "data": hoteles,
    }
    
#Consulta específica
@router.get("/{id}", response_model=HotelItemResponse)
def obtener_hotel(id:int, db: Session = Depends(get_db)):
    """
    Busca y retorna un hotel específico según su ID.
    Si no existe un hotel con ese ID, lanza una excepción HTTP 404.
    """
    service = HotelService(db)
    hotel = service.get_by_id(id)
    if not hotel:
        raise HTTPException(status_code=404, detail="Hotel no encontrado")
    return {
        "success": True,
        "message": "Hotel obtenido correctamente",
        "data": hotel,
    }

#Agregar un hotel
@router.post("/", response_model=HotelItemResponse, status_code=status.HTTP_201_CREATED)
async def crear_hotel(new_hotel: HotelCreate,db: Session = Depends(get_db)):
    """
    Recibe los datos validados por Pydantic y los envía al servicio para persistencia.
    """
    service = HotelService(db)
    hotel_creado = service.create(new_hotel)
    return {
        "success": True,
        "message": "Hotel creado correctamente",
        "data": hotel_creado,
  
    }
    
@router.put("/{id}", response_model=HotelItemResponse)
async def actualizar_hotel(id:int, hotel:HotelUpdate,db: Session = Depends(get_db)):
    """
    Realiza una actualización parcial. Solo se modifican los campos enviados.
    """
    service = HotelService(db)
    hotel_actualizado = service.update(id, hotel)
    if not hotel_actualizado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No se pudo actualizar: Hotel no encontrado"
        )
    return {
        "success": True,
        "message": "Hotel actualizado correctamente",
        "data": hotel_actualizado,
    }

@router.delete("/{hotel_id}", response_model=HotelDeleteResponse)
async def eliminar_hotel(hotel_id: int, db: Session = Depends(get_db)):
    """
    Solicita al servicio la eliminación. Si tiene éxito, retorna 204 (No Content).
    """
    service = HotelService(db)
    exito = service.delete(hotel_id)
    if not exito:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No se pudo eliminar: Hotel no encontrado"
        )
    return {
        "success": True,
        "message": "Hotel eliminado correctamente",
        "data": {"deleted_id": hotel_id},
    }