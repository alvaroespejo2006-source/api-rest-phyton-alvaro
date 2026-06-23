from sqlalchemy.orm import Session
from models.client import Client
from schemas.client import ClientCreate, ClientUpdate
from fastapi import HTTPException, status


class ClientService:
    """Agrupa las operaciones CRUD de clientes sobre una sesion de BD."""

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.query(Client).all()

    def get_by_id(self, client_id: int):
        return self.db.query(Client).filter(Client.id == client_id).first()

    def create(self, client_in: ClientCreate):
        db_client = Client(**client_in.model_dump())
        self.db.add(db_client)
        self.db.commit()
        self.db.refresh(db_client)
        return db_client

    def update(self, client_id: int, client_in: ClientUpdate):
        db_client = self.get_by_id(client_id)
        if db_client:
            update_data = client_in.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                setattr(db_client, key, value)
            self.db.commit()
            self.db.refresh(db_client)
        return db_client

    def delete(self, client_id: int):
        db_client = self.get_by_id(client_id)
        if db_client:
            self.db.delete(db_client)
            self.db.commit()
            return True
        return False