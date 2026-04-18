# Mini API de Juegos en Flask

API REST completa para gestionar una colección de videojuegos clásicos.

## Instalación y Configuración

### 1. Crear y activar virtualenv

**En Linux/macOS:**
```bash
python -m venv venv
source venv/bin/activate
```

**En Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Ejecutar la API

```bash
python app.py
```

La API estará disponible en `http://localhost:5000`

## Endpoints Disponibles

### GET /api/juegos
Obtiene la lista completa de juegos.

**Respuesta (200):**
```json
[
  {
    "id": 1,
    "titulo": "The Legend of Zelda",
    "genero": "aventura",
    "anio": 1986,
    "plataforma": "NES",
    "rating": 9.5
  }
]
```

### GET /api/juegos/<id>
Obtiene un juego específico.

**Respuesta (200):**
```json
{
  "id": 1,
  "titulo": "The Legend of Zelda",
  "genero": "aventura",
  "anio": 1986,
  "plataforma": "NES",
  "rating": 9.5
}
```

### POST /api/juegos
Crea un nuevo juego.

**Request:**
```json
{
  "titulo": "Nuevo Juego",
  "genero": "aventura",
  "anio": 2024,
  "plataforma": "Nintendo Switch",
  "rating": 8.5
}
```

**Respuesta (201):** El juego creado con ID asignado

### PUT /api/juegos/<id>
Actualiza un juego existente.

**Request:**
```json
{
  "rating": 9.0
}
```

**Respuesta (200):** El juego actualizado

### DELETE /api/juegos/<id>
Elimina un juego.

**Respuesta (204):** Sin contenido (pero juego eliminado)

## Testing con curl

```bash
# Ver todos los juegos
curl http://localhost:5000/api/juegos

# Ver un juego específico
curl http://localhost:5000/api/juegos/1

# Crear un juego
curl -X POST http://localhost:5000/api/juegos \
  -H "Content-Type: application/json" \
  -d '{"titulo":"Nuevo","genero":"acción","anio":2024,"plataforma":"PS5","rating":8.5}'

# Actualizar
curl -X PUT http://localhost:5000/api/juegos/1 \
  -H "Content-Type: application/json" \
  -d '{"rating":9.5}'

# Eliminar
curl -X DELETE http://localhost:5000/api/juegos/1
```

## Estructura del Proyecto

```
flask-game-api/
├── venv/                 # Virtualenv
├── app.py               # Aplicación principal
├── juegos.json          # Base de datos en JSON
├── requirements.txt     # Dependencias
└── README.md           # Este archivo
```

## Tecnologías

- **Flask** — Framework web minimalista en Python
- **JSON** — Almacenamiento de datos
- **Python 3.8+**
