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
async def obtener_reservacion(db: Session = Depends(get_db)):
    """
    Llama al servicio para obtener la lista completa de reservacion.
    """
    service = ReservationService(db)
    reservacion = service.get_all()
    return {
        "success": True,
        "message": "Reservaciones obtenidos correctamente",
        "data": reservacion,
    }
    
#Consulta específica
@router.get("/{id}", response_model=ReservationItemResponse)
def obtener_reservacion(id:int, db: Session = Depends(get_db)):
    """
    Busca y retorna un reserva específico según su ID.
    Si no existe un reserva con ese ID, lanza una excepción HTTP 404.
    """
    service = ReservationService(db)
    reservacion = service.get_by_id(id)
    if not reservacion:
        raise HTTPException(status_code=404, detail="Reserva no encontrado")
    return {
        "success": True,
        "message": "Reserva obtenido correctamente",
        "data": reservacion,
    }

#Agregar un reserva
@router.post("/", response_model=ReservationItemResponse, status_code=status.HTTP_201_CREATED)
async def crear_reservacion(new_reservation: ReservationCreate,db: Session = Depends(get_db)):
    """
    Recibe los datos validados por Pydantic y los envía al servicio para persistencia.
    """
    service = ReservationService(db)
    reservacion_creado = service.create(new_reservation)
    return {
        "success": True,
        "message": "Reserva creado correctamente",
        "data": reservacion_creado,
  
    }
    
@router.put("/{id}", response_model=ReservationItemResponse)
async def actualizar_reservacion(id:int, reservacion:ReservationUpdate,db: Session = Depends(get_db)):
    """
    Realiza una actualización parcial. Solo se modifican los campos enviados.
    """
    service = ReservationService(db)
    reservacion_actualizado = service.update(id, reservacion)
    if not reservacion_actualizado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No se pudo actualizar: Reserva no encontrado"
        )
    return {
        "success": True,
        "message": "Reserva actualizado correctamente",
        "data": reservacion_actualizado,
    }

@router.delete("/{reservacion_id}", response_model=ReservationDeleteResponse)
async def eliminar_reservacion(reservacion_id: int, db: Session = Depends(get_db)):
    """
    Solicita al servicio la eliminación. Si tiene éxito, retorna 204 (No Content).
    """
    service = ReservationService(db)
    exito = service.delete(reservacion_id)
    if not exito:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No se pudo eliminar: Reserva no encontrado"
        )
    return {
        "success": True,
        "message": "Reserva eliminado correctamente",
        "data": {"deleted_id": reservacion_id},
    }