from sqlalchemy.orm import Session
from AlekTours.models.reservation import Reservation
from AlekTours.schemas.reservation import ReservationCreate, ReservationUpdate
from fastapi import HTTPException, status
from AlekTours.models.reservation import Reservation

def _validar_reserva(self, reserva_id: int):

    """Método interno auxiliar para verificar si una reserva existe en la BD."""
    reservation_exists = self.db.query(Reservation).filter(Reservation.id == reserva_id).first()
    if not reservation_exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Operación inválida: La reserva con ID {reserva_id} no existe."
        )

def create(self, reservation_in: ReservationCreate):

    """Crea un nuevo reserva a partir del esquema de entrada y lo persiste."""
    # 1. VALIDACIÓN: Asegurar que la reserva asignada al nuevo reserva exista
    self._validar_reserva(reservation_in.reserva_id)

    # 2. PERSISTENCIA: Si la reserva existe, procedemos a guardar el reserva
    db_reservation = Reservation(**reservation_in.model_dump())

    self.db.add(db_reservation) # Agrega el nuevo reserva a la sesion de trabajo
    self.db.commit()# Guarda los cambios en la base de datos
    self.db.refresh(db_reservation) # Refresca el objeto con los datos actualizados (como el ID generado)
    return db_reservation

def update(self, reservation_id: int, reservation_in: ReservationUpdate):

    """Actualiza una reserva existente con los campos enviados."""
    db_reservation = self.get_by_id(reservation_id)
    if db_reservation:
        # Solo actualiza los campos que fueron enviados (exclude_unset=True)
        update_data = reservation_in.model_dump(exclude_unset=True)

        # === VALIDACIÓN DE LA LLAVE FORÁNEA ===
        # Si el usuario intenta modificar la reserva del reserva, verificamos que sea válida
        if "reserva_id" in update_data:
            self._validar_reserva(update_data["reservas_id"])
        # ======================================
        for key, value in update_data.items():
            setattr(db_reservation, key, value)
        self.db.commit() # Guarda los cambios en la base de datos
        self.db.refresh(db_reservation) # Refresca el objeto con los datos actualizados
    return db_reservation
class ReservationService:
    """Agrupa las operaciones CRUD de reservas sobre una sesion de BD."""

    def __init__(self, db: Session):
        """Recibe una sesion de SQLAlchemy ya creada por la capa de conexion."""
        self.db = db

    def get_all(self):
        """Devuelve todas las reservas almacenadas."""
        return self.db.query(Reservation).all()

    def get_by_id(self, reservation_id: int):
        """Busca una reserva por su identificador y devuelve el primero que coincida."""
        return self.db.query(Reservation).filter(Reservation.id == reservation_id).first()
    
    def create(self, reservation_in: ReservationCreate):
        """Crea un nuevo reserva a partir del esquema de entrada y lo persiste."""
        db_reservation = Reservation(**reservation_in.model_dump())
        self.db.add(db_reservation) # Agrega el nuevo reserva a la sesion de trabajo
        self.db.commit()# Guarda los cambios en la base de datos
        self.db.refresh(db_reservation) # Refresca el objeto con los datos actualizados (como el ID generado)
        return db_reservation

def update(self, reservation_id: int, reservation_in: ReservationUpdate):
    """Actualiza una reserva existente con los campos enviados."""
    db_reservation = self.get_by_id(reservation_id)
    if db_reservation:
        # Solo actualiza los campos que fueron enviados (exclude_unset=True)
        update_data = reservation_in.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_reservation, key, value)
        self.db.commit() # Guarda los cambios en la base de datos
        self.db.refresh(db_reservation) # Refresca el objeto con los datos actualizados
    return db_reservation

def delete(self, reservation_id: int):
    """Elimina una reserva por ID y devuelve True si la operacion se completo."""
    db_reservation = self.get_by_id(reservation_id)
    if db_reservation:
        self.db.delete(db_reservation)# Elimina la reserva de la sesion de trabajo
        self.db.commit()# Guarda los cambios en la base de datos
        return True
    return False