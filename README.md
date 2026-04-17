# Backend Codex API

Backend en Python para integracion con aplicaciones web. Incluye autenticacion con JWT, recuperacion de contrasena, CRUD de catalogo de productos, modulo de cotizaciones y generacion de PDF corporativo.

## Stack

- FastAPI
- SQLAlchemy
- JWT
- ReportLab
- Pytest

## Arquitectura

```text
app/
  api/        # Rutas y contratos HTTP
  core/       # Configuracion y seguridad
  db/         # Conexion y metadatos
  models/     # Modelos ORM
  schemas/    # DTOs de entrada y salida
  services/   # Casos de uso
  utils/      # Dependencias y PDF
tests/        # Pruebas unitarias y funcionales
docs/         # Guias de integracion
assets/       # Recursos corporativos
```

## Configuracion

1. Crear entorno virtual:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Instalar dependencias:

```bash
pip install -e ".[dev]"
```

3. Configurar variables:

```bash
cp .env.example .env
```

## Ejecucion

```bash
uvicorn app.main:app --reload
```

Documentacion:

- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`
- OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`

## Credenciales iniciales

Al iniciar, se crea un usuario administrador si no existe:

- email: valor de `DEFAULT_ADMIN_EMAIL`
- password: valor de `DEFAULT_ADMIN_PASSWORD`

## Endpoints principales

### Auth

- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `GET /api/v1/auth/me`
- `POST /api/v1/auth/forgot-password`
- `POST /api/v1/auth/reset-password`

### Productos

- `GET /api/v1/products`
- `POST /api/v1/products`
- `GET /api/v1/products/{id}`
- `PUT /api/v1/products/{id}`
- `DELETE /api/v1/products/{id}`

### Cotizaciones

- `GET /api/v1/quotes`
- `POST /api/v1/quotes`
- `GET /api/v1/quotes/{id}`
- `PUT /api/v1/quotes/{id}`
- `DELETE /api/v1/quotes/{id}`
- `GET /api/v1/quotes/{id}/pdf`

## Pruebas

```bash
pytest
```

Cobertura incluida:

- autenticacion y perfil
- recuperacion de contrasena
- CRUD de productos
- CRUD de cotizaciones
- generacion de PDF

## Consideraciones

- La base por defecto es SQLite para facilitar el arranque.
- El flujo de recuperacion devuelve el token en la respuesta solo para desarrollo. En produccion debe enviarse por email o proveedor transaccional.
- Para entornos productivos conviene agregar migraciones y almacenamiento de auditoria.
