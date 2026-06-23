from pydantic import BaseModel, Field
from typing import List, Optional

# 1. Esquema Base: Lo que es común a todos
class HotelBase(BaseModel):
    nombre: str =Field(...,max_length=70,min_length=3, example="Nombre_hotel")
    stock: int=Field(...,ge=0,examples=[10])
    precio:float=Field(...,ge=0,examples=[2030.5])
    categoria_id: int=Field(examples=[1]) #Agregamos el campo de categoría para relacionar el producto con su categoría (FK)
    
# 2. Esquema de Entrada: Lo que recibimos para crear un nuevo producto
class HotelCreate(HotelBase):
    pass

# 3. Esquema de Actualización: Lo que podemos modificar
class HotelUpdate(BaseModel):
    nombre: Optional[str] =Field(None,max_length=70,min_length=3, example="Jennifer Andrea")
    stock: Optional[int]=Field(None,ge=0,examples=[10])
    precio:Optional[float]=Field(None,ge=0,examples=[2030.5])

# 4. Esquema de Salida: Lo que ve el cliente
class HotelOut(HotelBase):
    id:int
    
    #Para base de datos
    class Config:
        from_attributes= True

class HotelDeleteResponse(BaseModel):
    message: str

class HotelItemResponse(BaseModel):
    success: bool
    message: str    
    data: HotelOut

    class Config:
        from_attributes = True

class HotelListResponse(BaseModel):
    success: bool
    message: str    
    data: List[HotelOut] 