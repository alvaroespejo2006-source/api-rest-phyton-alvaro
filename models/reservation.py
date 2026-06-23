# src/models/reservation.py
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from core.database import Base
from sqlalchemy import Column, Integer, String, ForeignKey


class Reservation(Base):
    __tablename__ = "reservas"
    id = Column(Integer, primary_key=True, index=True)
    client_id = Column(Integer, ForeignKey("clientes.id"), nullable=False)

    # Relación virtual: Una reserva pertenece a un cliente
    client = relationship("Client", back_populates="reservations")
