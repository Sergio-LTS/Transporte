from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_async_db
from .. import crud, schemas

router = APIRouter(prefix="/destinos", tags=["destinos"])

@router.post("/", response_model=schemas.DestinoRead)
async def create_destino(body: schemas.DestinoCreate, db: AsyncSession = Depends(get_async_db)):
    return await crud.crear_destino(db, body)

@router.get("/", response_model=list[schemas.DestinoRead])
async def read_destinos(db: AsyncSession = Depends(get_async_db)):
    return await crud.listar_destinos(db)

@router.get("/{destino_id}", response_model=schemas.DestinoRead)
async def read_destino(destino_id: int, db: AsyncSession = Depends(get_async_db)):
    d = await crud.obtener_destino(db, destino_id)
    if not d: raise HTTPException(404, "Destino no encontrado")
    return d

@router.put("/{destino_id}", response_model=schemas.DestinoRead)
async def update_destino(destino_id: int, body: schemas.DestinoUpdate, db: AsyncSession = Depends(get_async_db)):
    d = await crud.actualizar_destino(db, destino_id, body)
    if not d: raise HTTPException(404, "Destino no encontrado")
    return d

@router.delete("/{destino_id}")
async def delete_destino(destino_id: int, db: AsyncSession = Depends(get_async_db)):
    ok = await crud.borrar_destino(db, destino_id)
    if not ok: raise HTTPException(404, "Destino no encontrado")
    return {"detail": "Destino eliminado"}