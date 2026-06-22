from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

# Importamos la infraestructura
from core.database import get_db
from schemas.reservation import (
    ReservationCreate,
    ReservationDeleteResponse,
    ReservationItemResponse,
    ReservationListResponse,
    ReservationUpdate,
)
from service.reservations import ReservationService

router = APIRouter()

#Consulta general
@router.get("/", response_model=ReservationListResponse)
async def obtener_reserva(db: Session = Depends(get_db)):
    """
    Llama al servicio para obtener la lista completa de reserva.
    """
    service = ReservationService(db)
    reserva = service.get_all()
    return {
        "success": True,
        "message": "Reservas obtenidos correctamente",
        "data": reserva,
    }
    
#Consulta específica
@router.get("/{id}", response_model=ReservationItemResponse)
def obtener_reserva(id:int, db: Session = Depends(get_db)):
    """
    Busca y retorna un reserva específico según su ID.
    Si no existe un reserva con ese ID, lanza una excepción HTTP 404.
    """
    service = ReservationService(db)
    reserva = service.get_by_id(id)
    if not reserva:
        raise HTTPException(status_code=404, detail="Reserva no encontrado")
    return {
        "success": True,
        "message": "Reserva obtenido correctamente",
        "data": reserva,
    }

#Agregar un reserva
@router.post("/", response_model=ReservationItemResponse, status_code=status.HTTP_201_CREATED)
async def crear_reserva(new_reservation: ReservationCreate,db: Session = Depends(get_db)):
    """
    Recibe los datos validados por Pydantic y los envía al servicio para persistencia.
    """
    service = ReservationService(db)
    reserva_creado = service.create(new_reservation)
    return {
        "success": True,
        "message": "Reserva creado correctamente",
        "data": reserva_creado,
  
    }
    
@router.put("/{id}", response_model=ReservationItemResponse)
async def actualizar_reserva(id:int, reserva:ReservationUpdate,db: Session = Depends(get_db)):
    """
    Realiza una actualización parcial. Solo se modifican los campos enviados.
    """
    service = ReservationService(db)
    reserva_actualizado = service.update(id, reserva)
    if not reserva_actualizado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No se pudo actualizar: Reserva no encontrado"
        )
    return {
        "success": True,
        "message": "Reserva actualizado correctamente",
        "data": reserva_actualizado,
    }

@router.delete("/{reserva_id}", response_model=ReservationDeleteResponse)
async def eliminar_reserva(reserva_id: int, db: Session = Depends(get_db)):
    """
    Solicita al servicio la eliminación. Si tiene éxito, retorna 204 (No Content).
    """
    service = ReservationService(db)
    exito = service.delete(reserva_id)
    if not exito:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No se pudo eliminar: Reserva no encontrado"
        )
    return {
        "success": True,
        "message": "Reserva eliminado correctamente",
        "data": {"deleted_id": reserva_id},
    }