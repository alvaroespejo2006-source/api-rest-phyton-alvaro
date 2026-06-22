from sqlalchemy.orm import Session
from AlekTours.models.hotel import Hotel
from AlekTours.schemas.hotel import HotelCreate, HotelUpdate
from fastapi import HTTPException, status
from models.hotel import Hotel

def _validar_hotel(self, hotel_id: int):

    """Método interno auxiliar para verificar si una hotel existe en la BD."""
    hotel_exists = self.db.query(Hotel).filter(Hotel.id == hotel_id).first()
    if not hotel_exists:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Operación inválida: La hotel con ID {hotel_id} no existe."
        )

def create(self, hotel_in: HotelCreate):

    """Crea un nuevo hotel a partir del esquema de entrada y lo persiste."""
    # 1. VALIDACIÓN: Asegurar que la hotel asignada al nuevo hotel exista
    self._validar_hotel(hotel_in.hotel_id)

    # 2. PERSISTENCIA: Si la hotel existe, procedemos a guardar el hotel
    db_hotel = Hotel(**hotel_in.model_dump())

    self.db.add(db_hotel) # Agrega el nuevo hotel a la sesion de trabajo
    self.db.commit()# Guarda los cambios en la base de datos
    self.db.refresh(db_hotel) # Refresca el objeto con los datos actualizados (como el ID generado)
    return db_hotel

def update(self, hotel_id: int, hotel_in: HotelUpdate):

    """Actualiza un hotel existente con los campos enviados."""
    db_hotel = self.get_by_id(hotel_id)
    if db_hotel:
        # Solo actualiza los campos que fueron enviados (exclude_unset=True)
        update_data = hotel_in.model_dump(exclude_unset=True)

        # === VALIDACIÓN DE LA LLAVE FORÁNEA ===
        # Si el usuario intenta modificar la hotel del hotel, verificamos que sea válida
        if "hotel_id" in update_data:
            self._validar_hotel(update_data["hotels_id"])
        # ======================================
        for key, value in update_data.items():
            setattr(db_hotel, key, value)
        self.db.commit() # Guarda los cambios en la base de datos
        self.db.refresh(db_hotel) # Refresca el objeto con los datos actualizados
    return db_hotel
class HotelService:
    """Agrupa las operaciones CRUD de hotels sobre una sesion de BD."""

    def __init__(self, db: Session):
        """Recibe una sesion de SQLAlchemy ya creada por la capa de conexion."""
        self.db = db

    def get_all(self):
        """Devuelve todos los hotels almacenados."""
        return self.db.query(Hotel).all()

    def get_by_id(self, hotel_id: int):
        """Busca un hotel por su identificador y devuelve el primero que coincida."""
        return self.db.query(Hotel).filter(Hotel.id == hotel_id).first()
    
    def create(self, hotel_in: HotelCreate):
        """Crea un nuevo hotel a partir del esquema de entrada y lo persiste."""
        db_hotel = Hotel(**hotel_in.model_dump())
        self.db.add(db_hotel) # Agrega el nuevo hotel a la sesion de trabajo
        self.db.commit()# Guarda los cambios en la base de datos
        self.db.refresh(db_hotel) # Refresca el objeto con los datos actualizados (como el ID generado)
        return db_hotel

def update(self, hotel_id: int, hotel_in: HotelUpdate):
    """Actualiza un hotel existente con los campos enviados."""
    db_hotel = self.get_by_id(hotel_id)
    if db_hotel:
        # Solo actualiza los campos que fueron enviados (exclude_unset=True)
        update_data = hotel_in.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_hotel, key, value)
        self.db.commit() # Guarda los cambios en la base de datos
        self.db.refresh(db_hotel) # Refresca el objeto con los datos actualizados
    return db_hotel

def delete(self, hotel_id: int):
    """Elimina un hotel por ID y devuelve True si la operacion se completo."""
    db_hotel = self.get_by_id(hotel_id)
    if db_hotel:
        self.db.delete(db_hotel)# Elimina el hotel de la sesion de trabajo
        self.db.commit()# Guarda los cambios en la base de datos
        return True
    return False