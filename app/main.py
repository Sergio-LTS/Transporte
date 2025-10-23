from fastapi import FastAPI
from .database import Base, engine
from .routers import vehiculos, destinos, rutas, conductores, clientes


app = FastAPI(title="Transportes Sigmota")

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(vehiculos.router)
app.include_router(destinos.router)
app.include_router(rutas.router)
app.include_router(conductores.router)
app.include_router(clientes.router)

@app.get("/")
async def root():
    return {"ok": True, "nota": "Todas las rutas retornan a Bogota."}