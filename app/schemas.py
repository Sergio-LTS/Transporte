from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

# Destino
class DestinoBase(BaseModel):
    ciudad: str = Field(..., examples=["Villavicencio"])
    distancia_km: Optional[int] = Field(None, ge=0)

class DestinoCreate(DestinoBase): pass
class DestinoUpdate(BaseModel):
    ciudad: Optional[str] = None
    distancia_km: Optional[int] = Field(None, ge=0)

class DestinoRead(DestinoBase):
    id: int
    class Config: orm_mode = True

# Vehiculo
class VehiculoBase(BaseModel):
    placa: str = Field(..., examples=["ABC123"])
    capacidad: int = Field(40, ge=1)
    marca: Optional[str] = None

class VehiculoCreate(VehiculoBase): pass
class VehiculoUpdate(BaseModel):
    placa: Optional[str] = None
    capacidad: Optional[int] = Field(None, ge=1)
    marca: Optional[str] = None

class VehiculoRead(VehiculoBase):
    id: int
    class Config: orm_mode = True

# Ruta
class RutaBase(BaseModel):
    vehiculo_id: int
    destino_id: int
    hora_salida: Optional[datetime] = None

class RutaCreate(RutaBase): pass
class RutaUpdate(BaseModel):
    vehiculo_id: Optional[int] = None
    destino_id: Optional[int] = None
    hora_salida: Optional[datetime] = None

class RutaRead(RutaBase):
    id: int
    class Config: orm_mode = True

# Conductor
class ConductorBase(BaseModel):
    nombre: str
    cedula: str
    telefono: Optional[str] = None
    licencia: str
    vehiculo_id: Optional[int] = None

class ConductorCreate(ConductorBase): pass

class ConductorUpdate(BaseModel):
    nombre: Optional[str] = None
    cedula: Optional[str] = None
    telefono: Optional[str] = None
    licencia: Optional[str] = None
    vehiculo_id: Optional[int] = None

class ConductorRead(ConductorBase):
    id: int
    class Config: orm_mode = True


# Cliente
class ClienteBase(BaseModel):
    nombre: str
    correo: str
    telefono: Optional[str] = None

class ClienteCreate(ClienteBase): pass

class ClienteUpdate(BaseModel):
    nombre: Optional[str] = None
    correo: Optional[str] = None
    telefono: Optional[str] = None

class ClienteRead(ClienteBase):
    id: int
    class Config: orm_mode = True
