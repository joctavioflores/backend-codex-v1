# Guía de Integración Frontend React

## Contexto

Este documento resume prompts, referencias y flujos recomendados para consumir la API desde un frontend en React.

## Base URL sugerida

```text
http://127.0.0.1:8000/api/v1
```

## Estructura sugerida en React

```text
src/
  api/
    client.ts
    auth.ts
    products.ts
    quotes.ts
  features/
    auth/
    products/
    quotes/
  hooks/
  pages/
  types/
```

## Prompt 1: cliente HTTP base

```md
Crea un cliente HTTP en React con TypeScript usando axios.
Requisitos:
- Base URL configurable por variable de entorno `VITE_API_URL`
- Interceptor para inyectar el bearer token
- Manejo centralizado de errores 401
- Exportar helpers `get`, `post`, `put`, `delete`
- Mantener tipado estricto y codigo modular
```

## Prompt 2: autenticación

```md
Implementa en React un modulo de autenticacion con TypeScript.
Requisitos:
- Pantallas de login, perfil, recuperar contraseña y restablecer contraseña
- Guardar token JWT en memoria y persistirlo de forma controlada
- Hook `useAuth`
- Formularios con validacion
- Redireccion cuando el usuario no esta autenticado
- Consumir endpoints `/auth/login`, `/auth/me`, `/auth/forgot-password`, `/auth/reset-password`
```

## Prompt 3: catálogo de productos

```md
Implementa en React un CRUD de productos.
Requisitos:
- Tabla paginable o lista responsive
- Formulario para crear y editar
- Confirmacion para eliminar
- Estados de carga, error y exito
- Tipos TypeScript alineados al backend
- Consumir `/products`
```

## Prompt 4: cotizaciones

```md
Implementa en React el modulo de cotizaciones.
Requisitos:
- Crear, editar, listar y eliminar cotizaciones
- Permitir agregar multiples productos y cantidades
- Calcular subtotales y total en UI para previsualizacion
- Descargar o visualizar el PDF de la cotizacion
- Consumir `/quotes` y `/quotes/{id}/pdf`
```

## Prompt 5: documentación tipada desde OpenAPI

```md
Genera tipos TypeScript y clientes de consumo para React a partir del OpenAPI del backend.
Requisitos:
- Fuente: `/openapi.json`
- Mantener separacion entre tipos generados y capa de adaptacion
- No mezclar logica de UI con transporte HTTP
```

## Referencias de endpoints

### Auth

```text
POST   /auth/register
POST   /auth/login
GET    /auth/me
POST   /auth/forgot-password
POST   /auth/reset-password
```

### Productos

```text
GET    /products
POST   /products
GET    /products/{id}
PUT    /products/{id}
DELETE /products/{id}
```

### Cotizaciones

```text
GET    /quotes
POST   /quotes
GET    /quotes/{id}
PUT    /quotes/{id}
DELETE /quotes/{id}
GET    /quotes/{id}/pdf
```

## Headers recomendados

```text
Authorization: Bearer <token>
Content-Type: application/json
Accept: application/json
```

## Tipos base sugeridos en frontend

```ts
export interface LoginRequest {
  email: string;
  password: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: "bearer";
}

export interface Product {
  id: number;
  sku: string;
  name: string;
  description?: string | null;
  price: string;
  currency: string;
}

export interface QuoteItemInput {
  product_id: number;
  quantity: number;
}

export interface Quote {
  id: number;
  folio: string;
  customer_name: string;
  customer_email: string;
  notes?: string | null;
  status: "draft" | "sent" | "approved" | "rejected";
  total: string;
  items: Array<{
    id: number;
    product_id: number;
    product_name: string;
    quantity: number;
    unit_price: string;
    subtotal: string;
  }>;
}
```

## Recomendaciones de implementación

- Usar React Query o Zustand segun la estrategia de estado.
- Mantener el token fuera de componentes y centralizarlo en una capa de sesion.
- Consumir el OpenAPI para evitar desalineacion entre frontend y backend.
- Mostrar mensajes de error del backend de forma controlada y sin exponer detalles internos.
