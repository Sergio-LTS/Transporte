from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from . import models, schemas

# Vehiculo
async def crear_vehiculo(db: AsyncSession, data: schemas.VehiculoCreate):
    v = models.Vehiculo(**data.dict())
    db.add(v); await db.commit(); await db.refresh(v); return v

async def listar_vehiculos(db: AsyncSession):
    res = await db.execute(select(models.Vehiculo))
    return res.scalars().all()

async def obtener_vehiculo(db: AsyncSession, vehiculo_id: int):
    return await db.get(models.Vehiculo, vehiculo_id)

async def actualizar_vehiculo(db: AsyncSession, vehiculo_id: int, data: schemas.VehiculoUpdate):
    v = await obtener_vehiculo(db, vehiculo_id)
    if not v: return None
    for k, val in data.dict(exclude_unset=True).items(): setattr(v, k, val)
    await db.commit(); await db.refresh(v); return v

async def borrar_vehiculo(db: AsyncSession, vehiculo_id: int):
    v = await obtener_vehiculo(db, vehiculo_id)
    if not v: return None
    await db.delete(v); await db.commit(); return True

# Destino
async def crear_destino(db: AsyncSession, data: schemas.DestinoCreate):
    d = models.Destino(**data.dict())
    db.add(d); await db.commit(); await db.refresh(d); return d

async def listar_destinos(db: AsyncSession):
    res = await db.execute(select(models.Destino))
    return res.scalars().all()

async def obtener_destino(db: AsyncSession, destino_id: int):
    return await db.get(models.Destino, destino_id)

async def actualizar_destino(db: AsyncSession, destino_id: int, data: schemas.DestinoUpdate):
    d = await obtener_destino(db, destino_id)
    if not d: return None
    for k, val in data.dict(exclude_unset=True).items(): setattr(d, k, val)
    await db.commit(); await db.refresh(d); return d

async def borrar_destino(db: AsyncSession, destino_id: int):
    d = await obtener_destino(db, destino_id)
    if not d: return None
    await db.delete(d); await db.commit(); return True

# Ruta
async def crear_ruta(db: AsyncSession, data: schemas.RutaCreate):
    r = models.Ruta(**data.dict())
    db.add(r); await db.commit(); await db.refresh(r); return r

async def listar_rutas(db: AsyncSession):
    res = await db.execute(select(models.Ruta))
    return res.scalars().all()

async def obtener_ruta(db: AsyncSession, ruta_id: int):
    return await db.get(models.Ruta, ruta_id)

async def actualizar_ruta(db: AsyncSession, ruta_id: int, data: schemas.RutaUpdate):
    r = await obtener_ruta(db, ruta_id)
    if not r: return None
    for k, val in data.dict(exclude_unset=True).items(): setattr(r, k, val)
    await db.commit(); await db.refresh(r); return r

async def borrar_ruta(db: AsyncSession, ruta_id: int):
    r = await obtener_ruta(db, ruta_id)
    if not r: return None
    await db.delete(r); await db.commit(); return True

# CONDUCTOR
async def crear_conductor(db: AsyncSession, data: schemas.ConductorCreate):
    c = models.Conductor(**data.dict())
    db.add(c); await db.commit(); await db.refresh(c); return c

async def listar_conductores(db: AsyncSession):
    res = await db.execute(select(models.Conductor))
    return res.scalars().all()

async def obtener_conductor(db: AsyncSession, conductor_id: int):
    return await db.get(models.Conductor, conductor_id)

async def actualizar_conductor(db: AsyncSession, conductor_id: int, data: schemas.ConductorUpdate):
    c = await obtener_conductor(db, conductor_id)
    if not c: return None
    for k, val in data.dict(exclude_unset=True).items():
        setattr(c, k, val)
    await db.commit(); await db.refresh(c); return c

async def borrar_conductor(db: AsyncSession, conductor_id: int):
    c = await obtener_conductor(db, conductor_id)
    if not c: return None
    await db.delete(c); await db.commit(); return True

# CLIENTE
async def crear_cliente(db: AsyncSession, data: schemas.ClienteCreate):
    cli = models.Cliente(**data.dict())
    db.add(cli); await db.commit(); await db.refresh(cli); return cli

async def listar_clientes(db: AsyncSession):
    res = await db.execute(select(models.Cliente))
    return res.scalars().all()

async def obtener_cliente(db: AsyncSession, cliente_id: int):
    return await db.get(models.Cliente, cliente_id)

async def actualizar_cliente(db: AsyncSession, cliente_id: int, data: schemas.ClienteUpdate):
    cli = await obtener_cliente(db, cliente_id)
    if not cli: return None
    for k, val in data.dict(exclude_unset=True).items():
        setattr(cli, k, val)
    await db.commit(); await db.refresh(cli); return cli

async def borrar_cliente(db: AsyncSession, cliente_id: int):
    cli = await obtener_cliente(db, cliente_id)
    if not cli: return None
    await db.delete(cli); await db.commit(); return True
