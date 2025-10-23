from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_async_db
from .. import crud, schemas

router = APIRouter(prefix="/vehiculos", tags=["vehiculos"])

@router.post("/", response_model=schemas.VehiculoRead)
async def create_vehiculo(body: schemas.VehiculoCreate, db: AsyncSession = Depends(get_async_db)):
    return await crud.crear_vehiculo(db, body)

@router.get("/", response_model=list[schemas.VehiculoRead])
async def read_vehiculos(db: AsyncSession = Depends(get_async_db)):
    return await crud.listar_vehiculos(db)

@router.get("/{vehiculo_id}", response_model=schemas.VehiculoRead)
async def read_vehiculo(vehiculo_id: int, db: AsyncSession = Depends(get_async_db)):
    v = await crud.obtener_vehiculo(db, vehiculo_id)
    if not v: raise HTTPException(404, "Vehículo no encontrado")
    return v

@router.put("/{vehiculo_id}", response_model=schemas.VehiculoRead)
async def update_vehiculo(vehiculo_id: int, body: schemas.VehiculoUpdate, db: AsyncSession = Depends(get_async_db)):
    v = await crud.actualizar_vehiculo(db, vehiculo_id, body)
    if not v: raise HTTPException(404, "Vehículo no encontrado")
    return v

@router.delete("/{vehiculo_id}")
async def delete_vehiculo(vehiculo_id: int, db: AsyncSession = Depends(get_async_db)):
    ok = await crud.borrar_vehiculo(db, vehiculo_id)
    if not ok: raise HTTPException(404, "Vehículo no encontrado")
    return {"detail": "Vehículo eliminado"}