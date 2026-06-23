from sqlalchemy.orm import Session
from models.reservation import Reservation
from schemas.reservation import ReservationCreate, ReservationUpdate
from fastapi import HTTPException, status


class ReservationService:
    """Agrupa las operaciones CRUD de reservas sobre una sesion de BD."""

    def __init__(self, db: Session):
        """Recibe una sesion de SQLAlchemy ya creada por la capa de conexion."""
        self.db = db

    def _validar_cliente(self, client_id: int):
        """Método interno auxiliar para verificar si un cliente existe en la BD."""
        from models.client import Client
        client_exists = self.db.query(Client).filter(Client.id == client_id).first()
        if not client_exists:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Operación inválida: El cliente con ID {client_id} no existe."
            )

    def get_all(self):
        """Devuelve todas las reservas almacenadas."""
        return self.db.query(Reservation).all()

    def get_by_id(self, reservation_id: int):
        """Busca una reserva por su identificador y devuelve el primero que coincida."""
        return self.db.query(Reservation).filter(Reservation.id == reservation_id).first()

    def create(self, reservation_in: ReservationCreate):
        """Crea una nueva reserva a partir del esquema de entrada y la persiste."""
        self._validar_cliente(reservation_in.client_id)
        db_reservation = Reservation(**reservation_in.model_dump())
        self.db.add(db_reservation)
        self.db.commit()
        self.db.refresh(db_reservation)
        return db_reservation

    def update(self, reservation_id: int, reservation_in: ReservationUpdate):
        """Actualiza una reserva existente con los campos enviados."""
        db_reservation = self.get_by_id(reservation_id)
        if db_reservation:
            update_data = reservation_in.model_dump(exclude_unset=True)
            if "client_id" in update_data:
                self._validar_cliente(update_data["client_id"])
            for key, value in update_data.items():
                setattr(db_reservation, key, value)
            self.db.commit()
            self.db.refresh(db_reservation)
        return db_reservation

    def delete(self, reservation_id: int):
        """Elimina una reserva por ID y devuelve True si la operacion se completo."""
        db_reservation = self.get_by_id(reservation_id)
        if db_reservation:
            self.db.delete(db_reservation)
            self.db.commit()
            return True
        return False