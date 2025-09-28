# Labtica TEC - API Server

API RESTful desarrollada con Laravel 12 para la gestión de inventario de items.

## Instalación y Configuración

### Prerrequisitos

- PHP ^8.2
- Composer
- Base de datos (MySQL)

### Configuración Inicial

1. **Instalar dependencias:**

```bash
composer install
```

2. **Configurar variables de entorno:**

```bash
cp .env.example .env
php artisan key:generate
```

3. **Configurar base de datos en `.env`:**

```env
DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=labtica_tec
DB_USERNAME=your_username
DB_PASSWORD=your_password
```

4. **Ejecutar migraciones y seeders:**

```bash
php artisan migrate
php artisan db:seed --class=ItemSeeder
```

5. **Iniciar servidor de desarrollo:**

```bash
php artisan serve
```

La API estará disponible en: `http://localhost:8000`

## Modelo de Datos - Items

### Estructura del Item

Los items representan productos en el inventario con los siguientes campos:

| Campo         | Tipo         | Descripción                            | Validaciones                            |
| ------------- | ------------ | -------------------------------------- | --------------------------------------- |
| `id`          | Integer      | Identificador único (auto-incremental) | -                                       |
| `name`        | String       | Nombre del producto                    | Requerido, mín: 4 chars, máx: 255 chars |
| `description` | Text         | Descripción detallada del producto     | Requerido, mín: 5 chars                 |
| `price`       | Decimal(8,2) | Precio del producto                    | Requerido, numérico, mín: 0             |
| `stock`       | Integer      | Cantidad disponible en inventario      | Requerido, entero, mín: 0               |
| `created_at`  | Timestamp    | Fecha de creación                      | Auto-generado                           |
| `updated_at`  | Timestamp    | Fecha de última actualización          | Auto-generado                           |

## Endpoints de la API

**Base URL:** `http://localhost:8000/api`

### 1. Listar todos los Items

```http
GET /api/items
```

**Respuesta exitosa (200):**

```json
{
    "current_page": 1,
    "data": [
        {
            "id": 1,
            "name": "Laptop Dell XPS",
            "description": "Laptop para desarrollo con 16GB RAM y SSD 512GB",
            "price": "1299.99",
            "stock": 15,
            "created_at": "2025-09-28T10:30:00.000000Z",
            "updated_at": "2025-09-28T10:30:00.000000Z"
        }
    ],
    "first_page_url": "http://localhost:8000/api/items?page=1",
    "from": 1,
    "last_page": 4,
    "per_page": 15,
    "total": 50
}
```

### 2. Obtener un Item específico

```http
GET /api/items/{id}
```

**Parámetros:**

- `id` (integer): ID del item a consultar

**Respuesta exitosa (200):**

```json
{
    "id": 1,
    "name": "Laptop Dell XPS",
    "description": "Laptop para desarrollo con 16GB RAM y SSD 512GB",
    "price": "1299.99",
    "stock": 15,
    "created_at": "2025-09-28T10:30:00.000000Z",
    "updated_at": "2025-09-28T10:30:00.000000Z"
}
```

**Respuesta de error (404):**

```json
{
    "message": "No query results for model [App\\Models\\Item] {id}"
}
```

### 3. Crear un nuevo Item

```http
POST /api/items
```

**Headers:**

```
Content-Type: application/json
```

**Body (JSON):**

```json
{
    "name": "Mouse Logitech MX",
    "description": "Mouse inalámbrico ergonómico para productividad",
    "price": 89.99,
    "stock": 25
}
```

**Respuesta exitosa (201):**

```json
{
    "id": 51,
    "name": "Mouse Logitech MX",
    "description": "Mouse inalámbrico ergonómico para productividad",
    "price": "89.99",
    "stock": 25,
    "created_at": "2025-09-28T12:00:00.000000Z",
    "updated_at": "2025-09-28T12:00:00.000000Z"
}
```

**Respuesta de error de validación (422):**

```json
{
    "message": "The name field is required. (and 1 more error)",
    "errors": {
        "name": ["The name field is required."],
        "price": ["The price field must be a number."]
    }
}
```

### 4. Actualizar un Item existente

```http
PUT /api/items/{id}
```

**Parámetros:**

- `id` (integer): ID del item a actualizar

**Headers:**

```
Content-Type: application/json
```

**Body (JSON):**

```json
{
    "name": "Mouse Logitech MX Master 3",
    "description": "Mouse inalámbrico premium con scroll electromagnético",
    "price": 99.99,
    "stock": 20
}
```

**Respuesta exitosa (200):**

```json
{
    "id": 51,
    "name": "Mouse Logitech MX Master 3",
    "description": "Mouse inalámbrico premium con scroll electromagnético",
    "price": "99.99",
    "stock": 20,
    "created_at": "2025-09-28T12:00:00.000000Z",
    "updated_at": "2025-09-28T12:15:00.000000Z"
}
```

### 5. Eliminar un Item

```http
DELETE /api/items/{id}
```

**Parámetros:**

- `id` (integer): ID del item a eliminar

**Respuesta exitosa (200):**

```json
{
    "success": true
}
```

## Implementación Técnica

### Arquitectura MVC

- **Model:** `App\Models\Item` - Eloquent ORM model
- **Controller:** `App\Http\Controllers\ItemsController` - Lógica de negocio
- **Routes:** `routes/api.php` - Definición de endpoints RESTful

### Características Implementadas

#### CRUD Completo

- **Create:** Creación de items con validación
- **Read:** Listado paginado y consulta individual
- **Update:** Actualización completa de items
- **Delete:** Eliminación de items

#### Validaciones de Datos

- Nombres: mínimo 4 caracteres, máximo 255
- Descripciones: mínimo 5 caracteres
- Precios: valores numéricos no negativos
- Stock: valores enteros no negativos

#### Paginación Automática

- Listado de items con paginación Laravel integrada
- 15 items por página por defecto
- Ordenamiento por fecha de creación (más recientes primero)

#### Factory y Seeders

- `ItemFactory`: Generación de datos de prueba con Faker
- `ItemSeeder`: Población de 50 items de ejemplo
- Datos realistas para desarrollo y testing

#### Índices de Base de Datos

- Índice en el campo `name` para consultas optimizadas
- Timestamps automáticos para auditoría

# Testing

## Descripción General

Se han implementado pruebas completas para el `ItemsController` que incluyen todas las operaciones CRUD y casos edge importantes.

## Archivos de Prueba

### 1. `ItemsControllerTest.php`

Pruebas principales del controlador que cubren:

#### Método `index`

- Retorna lista paginada de items ordenados por fecha de creación (desc)
- Retorna respuesta vacía cuando no hay items
- Maneja la paginación correctamente

#### Método `show`

- Retorna item específico cuando se proporciona ID válido
- Retorna 404 cuando el item no existe

#### Método `store`

- Crea nuevo item con datos válidos
- Valida campos requeridos
- Valida requisitos del campo `name` (min: 4, max: 255 caracteres)
- Valida requisitos del campo `description` (min: 5 caracteres)
- Valida requisitos del campo `price` (numérico, min: 0)
- Valida requisitos del campo `stock` (entero, min: 0)

#### Método `update`

- Actualiza item existente con datos válidos
- Valida todos los campos durante la actualización
- Retorna 404 cuando se intenta actualizar item inexistente

#### Método `destroy`

- Elimina item existente exitosamente
- Retorna 404 cuando se intenta eliminar item inexistente
- Verifica que el item se elimine realmente de la base de datos

#### Pruebas de Integración

- Puede realizar operaciones CRUD completas

### 2. `ItemsControllerEdgeCasesTest.php`

Pruebas de casos edge y situaciones especiales:

#### Pruebas de Valores Límite

- Acepta valores mínimos válidos
- Acepta longitud máxima válida para nombre (255 caracteres)

#### Validación de Tipos de Datos

- Maneja precios decimales correctamente
- Convierte números en string a tipos apropiados

#### Operaciones Concurrentes

- Maneja múltiples items siendo creados simultáneamente

#### Manejo de Datasets Grandes

- Maneja paginación con datasets grandes eficientemente
- Puede solicitar páginas específicas de resultados

#### Caracteres Especiales

- Maneja caracteres especiales en nombre y descripción

#### Rendimiento y Formato de Respuesta

- Retorna estructura JSON consistente para todas las operaciones

## Configuración de las Pruebas

### Características Técnicas

- **Framework**: Pest PHP (sobre PHPUnit)
- **Base de Datos**: SQLite en memoria (RefreshDatabase)
- **Factories**: Utilizan `ItemFactory` para generar datos de prueba
- **Estructura**: Pruebas organizadas con `describe()` e `it()` para mayor legibilidad

### Métricas de Cobertura

- **Total de Pruebas**: 27
- **Total de Aserciones**: 130
- **Métodos del Controlador Cubiertos**: 5/5 (100%)
- **Casos de Validación**: 11
- **Casos Edge**: 9

## Ejecución de las Pruebas

```bash
php artisan test
```

### Generar datos de prueba

```bash
php artisan db:seed --class=ItemSeeder
```

## Validaciones Cubiertas

### Campo `name`

- Requerido
- Tipo string
- Mínimo 4 caracteres
- Máximo 255 caracteres

### Campo `description`

- Requerido
- Tipo string
- Mínimo 5 caracteres

### Campo `price`

- Requerido
- Tipo numérico
- Valor mínimo 0

### Campo `stock`

- Requerido
- Tipo entero
- Valor mínimo 0

## Notas Importantes

1. Las pruebas utilizan `RefreshDatabase` para asegurar un estado limpio entre pruebas
2. Se implementan delays (`sleep(1)`) en algunas pruebas para garantizar orden temporal
3. Las pruebas verifican tanto la respuesta HTTP como la persistencia en base de datos
4. Se cubren casos de error 404 y validación 422
5. Se incluyen pruebas de integración que verifican flujos completos CRUD

## Tecnologías Utilizadas

- **Laravel 12:** Framework PHP
- **Eloquent ORM:** Mapeo objeto-relacional
- **Pest:** Framework de testing
- **Faker:** Generación de datos de prueba
- **Laravel Pint:** Estilo de código PHP

## Elección de tecnica

He optado por utilizar **Laravel 12** para el desarrollo del backend, ya que implementa el patrón **Modelo–Vista–Controlador (MVC)** con el cual ya tengo experiencia, lo que me permite estructurar la aplicación de manera clara y ordenada. Gracias a este enfoque, puedo separar la lógica de negocio de la capa de datos y aprovechar las herramientas que el framework ofrece para construir una API RESTful.

Además, Laravel integra el **Eloquent ORM**, que facilita la interacción con la base de datos mediante un modelo orientado a objetos, evitando la necesidad de escribir sentencias SQL manuales y reduciendo riesgos de inyección SQL. También cuenta con middleware para validación, manejo de errores y CORS, lo que agiliza la implementación de un backend seguro y eficiente.

Aquí te dejo una versión mejor estructurada y complementada para tu informe, con un texto introductorio más formal y explicativo:

---

## Sentencias SQL

A continuación se presentan las sentencias SQL utilizadas para la creación de la base de datos y la gestión de la tabla **`items`**, que corresponde al modelo definido en el backend con Laravel. Estas sentencias permiten realizar las operaciones principales de un **CRUD**: crear, insertar, actualizar y eliminar registros.

```sql
-- Crear base de datos
CREATE DATABASE labtica
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

-- Seleccionar la base de datos
USE labtica;

-- Crear tabla Items
CREATE TABLE items (
    id BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    price DECIMAL(8,2) NOT NULL,
    stock INT NOT NULL,
    created_at TIMESTAMP NULL DEFAULT NULL,
    updated_at TIMESTAMP NULL DEFAULT NULL,
    INDEX idx_items_name (name)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Insertar un item
INSERT INTO items (name, description, price, stock, created_at, updated_at)
VALUES ('Laptop Lenovo', 'Portátil con 16GB RAM y SSD 512GB', 3500.00, 10, NOW(), NOW());

-- Actualizar un item
UPDATE items
SET name = 'Laptop Lenovo Pro',
    description = 'Portátil con 32GB RAM y SSD 1TB',
    price = 4200.00,
    stock = 8,
    updated_at = NOW()
WHERE id = 1;

-- Eliminar un item
DELETE FROM items
WHERE id = 1;
```
