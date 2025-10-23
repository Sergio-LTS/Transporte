from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from .database import Base

class Vehiculo(Base):
    __tablename__ = "vehiculos"
    id = Column(Integer, primary_key=True, index=True)
    placa = Column(String, unique=True, index=True, nullable=False)
    capacidad = Column(Integer, nullable=False, default=40)
    marca = Column(String, nullable=True)
    rutas = relationship("Ruta", back_populates="vehiculo", cascade="all, delete-orphan")

class Destino(Base):
    __tablename__ = "destinos"
    id = Column(Integer, primary_key=True, index=True)
    ciudad = Column(String, unique=True, index=True, nullable=False)
    distancia_km = Column(Integer, nullable=True)
    rutas = relationship("Ruta", back_populates="destino", cascade="all, delete-orphan")

class Ruta(Base):
    __tablename__ = "rutas"
    id = Column(Integer, primary_key=True, index=True)
    vehiculo_id = Column(Integer, ForeignKey("vehiculos.id"), nullable=False)
    destino_id = Column(Integer, ForeignKey("destinos.id"), nullable=False)
    hora_salida = Column(DateTime, nullable=True)
    vehiculo = relationship("Vehiculo", back_populates="rutas")
    destino = relationship("Destino", back_populates="rutas")

class Conductor(Base):
    __tablename__ = "conductores"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    cedula = Column(String, unique=True, nullable=False)
    telefono = Column(String, nullable=True)
    licencia = Column(String, nullable=False)
    vehiculo_id = Column(Integer, ForeignKey("vehiculos.id"), unique=True)

    vehiculo = relationship("Vehiculo", backref="conductor")

class Cliente(Base):
    __tablename__ = "clientes"
    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    correo = Column(String, unique=True, index=True, nullable=False)
    telefono = Column(String, nullable=True)
