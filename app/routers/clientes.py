from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_async_db
from .. import crud, schemas

router = APIRouter(prefix="/clientes", tags=["clientes"])

@router.post("/", response_model=schemas.ClienteRead)
async def create_cliente(body: schemas.ClienteCreate, db: AsyncSession = Depends(get_async_db)):
    return await crud.crear_cliente(db, body)

@router.get("/", response_model=list[schemas.ClienteRead])
async def read_clientes(db: AsyncSession = Depends(get_async_db)):
    return await crud.listar_clientes(db)

@router.get("/{cliente_id}", response_model=schemas.ClienteRead)
async def read_cliente(cliente_id: int, db: AsyncSession = Depends(get_async_db)):
    cli = await crud.obtener_cliente(db, cliente_id)
    if not cli: raise HTTPException(404, "Cliente no encontrado")
    return cli

@router.put("/{cliente_id}", response_model=schemas.ClienteRead)
async def update_cliente(cliente_id: int, body: schemas.ClienteUpdate, db: AsyncSession = Depends(get_async_db)):
    cli = await crud.actualizar_cliente(db, cliente_id, body)
    if not cli: raise HTTPException(404, "Cliente no encontrado")
    return cli

@router.delete("/{cliente_id}")
async def delete_cliente(cliente_id: int, db: AsyncSession = Depends(get_async_db)):
    ok = await crud.borrar_cliente(db, cliente_id)
    if not ok: raise HTTPException(404, "Cliente no encontrado")
    return {"detail": "Cliente eliminado"}
