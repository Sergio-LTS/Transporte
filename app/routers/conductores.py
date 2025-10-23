from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_async_db
from .. import crud, schemas

router = APIRouter(prefix="/conductores", tags=["conductores"])

@router.post("/", response_model=schemas.ConductorRead)
async def create_conductor(body: schemas.ConductorCreate, db: AsyncSession = Depends(get_async_db)):
    return await crud.crear_conductor(db, body)

@router.get("/", response_model=list[schemas.ConductorRead])
async def read_conductores(db: AsyncSession = Depends(get_async_db)):
    return await crud.listar_conductores(db)

@router.get("/{conductor_id}", response_model=schemas.ConductorRead)
async def read_conductor(conductor_id: int, db: AsyncSession = Depends(get_async_db)):
    c = await crud.obtener_conductor(db, conductor_id)
    if not c: raise HTTPException(404, "Conductor no encontrado")
    return c

@router.put("/{conductor_id}", response_model=schemas.ConductorRead)
async def update_conductor(conductor_id: int, body: schemas.ConductorUpdate, db: AsyncSession = Depends(get_async_db)):
    c = await crud.actualizar_conductor(db, conductor_id, body)
    if not c: raise HTTPException(404, "Conductor no encontrado")
    return c

@router.delete("/{conductor_id}")
async def delete_conductor(conductor_id: int, db: AsyncSession = Depends(get_async_db)):
    ok = await crud.borrar_conductor(db, conductor_id)
    if not ok: raise HTTPException(404, "Conductor no encontrado")
    return {"detail": "Conductor eliminado"}
