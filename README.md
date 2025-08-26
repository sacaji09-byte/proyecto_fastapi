# API de Retos - FastAPI

Una API completa para gestionar retos y desafíos, construida con FastAPI.

## Características

- ✅ **CRUD completo de retos**: Crear, leer, actualizar y eliminar retos
- 🎯 **Sistema de puntos**: Cada reto otorga puntos al completarlo
- 📊 **Estados de retos**: Pendiente, en progreso, completado, cancelado
- 🏷️ **Categorías**: Organiza retos por categorías
- 🔍 **Filtros avanzados**: Por categoría, dificultad y estado
- 📈 **Estadísticas**: Métricas generales de retos y progreso
- 👥 **Múltiples usuarios**: Sistema de usuarios que completan retos
- 📅 **Fechas límite**: Opcional para retos con tiempo limitado

## Instalación

1. Clona el repositorio:
```bash
git clone <tu-repositorio>
cd proyecto_fastapi
```

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

3. Ejecuta la aplicación:
```bash
uvicorn main:app --reload
```

La API estará disponible en `http://localhost:8000`

## Documentación

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## Endpoints Principales

### Retos

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `POST` | `/retos/` | Crear un nuevo reto |
| `GET` | `/retos/` | Listar todos los retos (con filtros) |
| `GET` | `/retos/{id}` | Obtener un reto específico |
| `PUT` | `/retos/{id}` | Actualizar un reto |
| `DELETE` | `/retos/{id}` | Eliminar un reto |
| `POST` | `/retos/{id}/completar` | Completar un reto |

### Utilidades

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| `GET` | `/retos/categorias/` | Obtener todas las categorías |
| `GET` | `/retos/estadisticas/` | Obtener estadísticas generales |

## Ejemplos de Uso

### Crear un Reto

```bash
curl -X POST "http://localhost:8000/retos/" \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Aprender Python",
    "descripcion": "Completar un curso básico de Python",
    "dificultad": "medio",
    "puntos": 100,
    "categoria": "Programación"
  }'
```

### Listar Retos

```bash
# Todos los retos
curl "http://localhost:8000/retos/"

# Filtrar por categoría
curl "http://localhost:8000/retos/?categoria=Programación"

# Filtrar por dificultad
curl "http://localhost:8000/retos/?dificultad=facil"
```

### Completar un Reto

```bash
curl -X POST "http://localhost:8000/retos/1/completar" \
  -H "Content-Type: application/json" \
  -d '{"usuario": "john_doe"}'
```

## Modelo de Datos

### Reto

```json
{
  "id": 1,
  "titulo": "Aprender FastAPI",
  "descripcion": "Completar un tutorial completo de FastAPI",
  "dificultad": "medio",
  "puntos": 100,
  "fecha_limite": "2024-01-31T23:59:59",
  "categoria": "Programación",
  "estado": "pendiente",
  "fecha_creacion": "2024-01-01T10:00:00",
  "fecha_actualizacion": null,
  "completado_por": []
}
```

### Dificultades

- `facil`: Retos simples y rápidos
- `medio`: Retos que requieren más esfuerzo
- `dificil`: Retos desafiantes y complejos

### Estados

- `pendiente`: Reto creado pero no iniciado
- `en_progreso`: Reto en desarrollo
- `completado`: Reto finalizado exitosamente
- `cancelado`: Reto cancelado o abandonado

## Filtros Disponibles

- **categoria**: Filtrar por categoría específica
- **dificultad**: Filtrar por nivel de dificultad
- **estado**: Filtrar por estado del reto
- **skip**: Número de elementos a omitir (paginación)
- **limit**: Número máximo de elementos a retornar

## Estadísticas

La API proporciona estadísticas generales incluyendo:
- Total de retos
- Retos completados
- Retos pendientes
- Retos en progreso
- Total de puntos ganados
- Porcentaje de completado

## Desarrollo

### Estructura del Proyecto

```
proyecto_fastapi/
├── main.py              # Aplicación principal FastAPI
├── requirements.txt     # Dependencias del proyecto
└── README.md           # Documentación
```

### Tecnologías Utilizadas

- **FastAPI**: Framework web moderno y rápido
- **Pydantic**: Validación de datos y serialización
- **Uvicorn**: Servidor ASGI para producción

## Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

