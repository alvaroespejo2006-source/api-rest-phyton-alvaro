from pydantic import BaseModel, Field
from typing import List, Optional
from schemas.client import ClientOut


# 1. Esquema Base: Lo que es común a todos
class ReservationBase(BaseModel):
    id: int =Field(...,ge=0,examples=[10])
    client_id: int =Field(...,ge=0,examples=[10])


# 2. Esquema de Entrada: Lo que recibimos para crear un nuevo producto
class ReservationCreate(ReservationBase):
    pass

# 3. Esquema de Actualización: Lo que podemos modificar
class ReservationUpdate(BaseModel):
    id: Optional[int] =Field(...,ge=0,examples=[10])
    client_id: Optional[int] =Field(None,ge=0,examples=[10])



# 4. Esquema de Salida: Lo que ve el cliente
class ReservationOut(ReservationBase):
    id:int
    
    #Para base de datos
    class Config:
        from_attributes= True

class ReservationDeleteResponse(BaseModel):
    message: str

class ReservationItemResponse(BaseModel):
    success: bool
    message: str    
    data: ReservationOut

    class Config:
        from_attributes = True

class ReservationListResponse(BaseModel):
    success: bool
    message: str    
    data: List[ReservationOut] 