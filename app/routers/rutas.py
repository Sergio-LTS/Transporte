from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_async_db
from .. import crud, schemas, models

router = APIRouter(prefix="/rutas", tags=["rutas"])

@router.post("/", response_model=schemas.RutaRead)
async def create_ruta(body: schemas.RutaCreate, db: AsyncSession = Depends(get_async_db)):
    if not await db.get(models.Vehiculo, body.vehiculo_id):
        raise HTTPException(400, "Vehículo inválido")
    if not await db.get(models.Destino, body.destino_id):
        raise HTTPException(400, "Destino inválido")
    return await crud.crear_ruta(db, body)

@router.get("/", response_model=list[schemas.RutaRead])
async def read_rutas(db: AsyncSession = Depends(get_async_db)):
    return await crud.listar_rutas(db)

@router.get("/{ruta_id}", response_model=schemas.RutaRead)
async def read_ruta(ruta_id: int, db: AsyncSession = Depends(get_async_db)):
    r = await crud.obtener_ruta(db, ruta_id)
    if not r: raise HTTPException(404, "Ruta no encontrada")
    return r

@router.put("/{ruta_id}", response_model=schemas.RutaRead)
async def update_ruta(ruta_id: int, body: schemas.RutaUpdate, db: AsyncSession = Depends(get_async_db)):
    r = await crud.actualizar_ruta(db, ruta_id, body)
    if not r: raise HTTPException(404, "Ruta no encontrada")
    return r

@router.delete("/{ruta_id}")
async def delete_ruta(ruta_id: int, db: AsyncSession = Depends(get_async_db)):
    ok = await crud.borrar_ruta(db, ruta_id)
    if not ok: raise HTTPException(404, "Ruta no encontrada")
    return {"detail": "Ruta eliminada"}