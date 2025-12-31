from pydantic import BaseModel, ConfigDict, EmailStr
from datetime import datetime
from typing import Optional

# Schema para crear vehiculo
class VehicleCreate(BaseModel):
    client_id: int
    brand: str
    model: str
    year: int
    plate: str

# Schema simple del cliente
class ClientSimple(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    name: str
    cellphone: str
    email: Optional[EmailStr] = None

# Schema para leer vehiculo
class VehicleRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    client_id: int
    brand: str
    model: str
    year: int
    plate: str
    created_at: datetime
    updated_at: datetime
    client: ClientSimple

# Schema para actualizar vehiculo
class VehicleUpdate(BaseModel):
    brand: str | None = None
    model: str | None = None
    year: int | None = None
    plate: str | None = None
