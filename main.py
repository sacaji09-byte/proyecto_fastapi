from typing import Union, List, Optional
from datetime import datetime
from pydantic import BaseModel, Field
from fastapi import FastAPI, HTTPException, status
from enum import Enum

app = FastAPI(
    title="API de Retos",
    description="API para gestionar retos y desafíos",
    version="1.0.0"
)

# Modelos de datos
class Dificultad(str, Enum):
    FACIL = "facil"
    MEDIO = "medio"
    DIFICIL = "dificil"

class EstadoReto(str, Enum):
    PENDIENTE = "pendiente"
    EN_PROGRESO = "en_progreso"
    COMPLETADO = "completado"
    CANCELADO = "cancelado"

class RetoBase(BaseModel):
    titulo: str = Field(..., min_length=1, max_length=100, description="Título del reto")
    descripcion: str = Field(..., min_length=10, max_length=500, description="Descripción detallada del reto")
    dificultad: Dificultad = Field(..., description="Nivel de dificultad del reto")
    puntos: int = Field(..., ge=1, le=1000, description="Puntos que otorga completar el reto")
    fecha_limite: Optional[datetime] = Field(None, description="Fecha límite para completar el reto")
    categoria: str = Field(..., min_length=1, max_length=50, description="Categoría del reto")

class RetoCreate(RetoBase):
    pass

class RetoUpdate(BaseModel):
    titulo: Optional[str] = Field(None, min_length=1, max_length=100)
    descripcion: Optional[str] = Field(None, min_length=10, max_length=500)
    dificultad: Optional[Dificultad] = None
    puntos: Optional[int] = Field(None, ge=1, le=1000)
    fecha_limite: Optional[datetime] = None
    categoria: Optional[str] = Field(None, min_length=1, max_length=50)
    estado: Optional[EstadoReto] = None

class Reto(RetoBase):
    id: int
    estado: EstadoReto = EstadoReto.PENDIENTE
    fecha_creacion: datetime
    fecha_actualizacion: Optional[datetime] = None
    completado_por: Optional[List[str]] = Field(default_factory=list, description="Lista de usuarios que completaron el reto")

    class Config:
        from_attributes = True

# Base de datos simulada (en producción usarías una base de datos real)
retos_db = []
contador_id = 1

# Endpoints para retos
@app.post("/retos/", response_model=Reto, status_code=status.HTTP_201_CREATED)
def crear_reto(reto: RetoCreate):
    """Crear un nuevo reto"""
    global contador_id
    
    nuevo_reto = Reto(
        id=contador_id,
        titulo=reto.titulo,
        descripcion=reto.descripcion,
        dificultad=reto.dificultad,
        puntos=reto.puntos,
        fecha_limite=reto.fecha_limite,
        categoria=reto.categoria,
        fecha_creacion=datetime.now()
    )
    
    retos_db.append(nuevo_reto)
    contador_id += 1
    
    return nuevo_reto

@app.get("/retos/", response_model=List[Reto])
def listar_retos(
    skip: int = 0,
    limit: int = 100,
    categoria: Optional[str] = None,
    dificultad: Optional[Dificultad] = None,
    estado: Optional[EstadoReto] = None
):
    """Listar todos los retos con filtros opcionales"""
    retos_filtrados = retos_db
    
    if categoria:
        retos_filtrados = [r for r in retos_filtrados if r.categoria.lower() == categoria.lower()]
    
    if dificultad:
        retos_filtrados = [r for r in retos_filtrados if r.dificultad == dificultad]
    
    if estado:
        retos_filtrados = [r for r in retos_filtrados if r.estado == estado]
    
    return retos_filtrados[skip : skip + limit]

@app.get("/retos/{reto_id}", response_model=Reto)
def obtener_reto(reto_id: int):
    """Obtener un reto específico por ID"""
    for reto in retos_db:
        if reto.id == reto_id:
            return reto
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Reto con ID {reto_id} no encontrado"
    )

@app.put("/retos/{reto_id}", response_model=Reto)
def actualizar_reto(reto_id: int, reto_update: RetoUpdate):
    """Actualizar un reto existente"""
    for i, reto in enumerate(retos_db):
        if reto.id == reto_id:
            # Actualizar solo los campos proporcionados
            update_data = reto_update.dict(exclude_unset=True)
            for field, value in update_data.items():
                setattr(reto, field, value)
            
            reto.fecha_actualizacion = datetime.now()
            return reto
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Reto con ID {reto_id} no encontrado"
    )

@app.delete("/retos/{reto_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_reto(reto_id: int):
    """Eliminar un reto"""
    global retos_db
    
    for i, reto in enumerate(retos_db):
        if reto.id == reto_id:
            del retos_db[i]
            return
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Reto con ID {reto_id} no encontrado"
    )

@app.post("/retos/{reto_id}/completar")
def completar_reto(reto_id: int, usuario: str):
    """Marcar un reto como completado por un usuario"""
    for reto in retos_db:
        if reto.id == reto_id:
            if reto.estado == EstadoReto.COMPLETADO:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="El reto ya está completado"
                )
            
            if usuario not in reto.completado_por:
                reto.completado_por.append(usuario)
            
            reto.estado = EstadoReto.COMPLETADO
            reto.fecha_actualizacion = datetime.now()
            
            return {
                "mensaje": f"Reto '{reto.titulo}' completado por {usuario}",
                "puntos_ganados": reto.puntos,
                "total_completado_por": len(reto.completado_por)
            }
    
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=f"Reto con ID {reto_id} no encontrado"
    )

@app.get("/retos/categorias/")
def obtener_categorias():
    """Obtener todas las categorías disponibles"""
    categorias = list(set(reto.categoria for reto in retos_db))
    return {"categorias": categorias}

@app.get("/retos/estadisticas/")
def obtener_estadisticas():
    """Obtener estadísticas generales de los retos"""
    total_retos = len(retos_db)
    retos_completados = len([r for r in retos_db if r.estado == EstadoReto.COMPLETADO])
    retos_pendientes = len([r for r in retos_db if r.estado == EstadoReto.PENDIENTE])
    retos_en_progreso = len([r for r in retos_db if r.estado == EstadoReto.EN_PROGRESO])
    
    total_puntos = sum(r.puntos for r in retos_db if r.estado == EstadoReto.COMPLETADO)
    
    return {
        "total_retos": total_retos,
        "retos_completados": retos_completados,
        "retos_pendientes": retos_pendientes,
        "retos_en_progreso": retos_en_progreso,
        "total_puntos_ganados": total_puntos,
        "porcentaje_completado": (retos_completados / total_retos * 100) if total_retos > 0 else 0
    }

# Endpoints originales mantenidos
@app.get("/")
def read_root():
    return {
        "mensaje": "API de Retos",
        "version": "1.0.0",
        "endpoints": {
            "retos": "/retos/",
            "documentacion": "/docs"
        }
    }

@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}

# Crear algunos retos de ejemplo al iniciar la aplicación
@app.on_event("startup")
async def crear_retos_ejemplo():
    retos_ejemplo = [
        RetoCreate(
            titulo="Aprender FastAPI",
            descripcion="Completar un tutorial completo de FastAPI y crear una API básica",
            dificultad=Dificultad.MEDIO,
            puntos=100,
            categoria="Programación"
        ),
        RetoCreate(
            titulo="Ejercicio diario",
            descripcion="Realizar 30 minutos de ejercicio físico durante 7 días consecutivos",
            dificultad=Dificultad.FACIL,
            puntos=50,
            categoria="Salud"
        ),
        RetoCreate(
            titulo="Leer un libro",
            descripcion="Leer un libro completo de al menos 200 páginas en un mes",
            dificultad=Dificultad.MEDIO,
            puntos=75,
            categoria="Educación"
        )
    ]
    
    for reto in retos_ejemplo:
        crear_reto(reto)