# Frontend - Sistema de Gestión de Items

Aplicación web construida con React, TypeScript y Vite para la gestión (CRUD) de items de inventario.

## Tecnologías Implementadas

- **React 19** - Framework principal
- **TypeScript** - Tipado estático
- **Vite** - Build tool y dev server
- **React Query (TanStack)** - Manejo de estado del servidor y cache
- **React Hook Form** - Manejo de formularios
- **Zod** - Validación de esquemas
- **Axios** - Cliente HTTP
- **React Router DOM** - Enrutamiento
- **SASS/SCSS** - Estilos con CSS Modules

## Funcionalidades Implementadas

### Gestión de Items

- **Listado paginado** de items con información completa
- **Creación** de nuevos items con validación
- **Edición** de items existentes
- **Eliminación** con confirmación de seguridad
- **Visualización detallada** de cada item

### Características de la Interfaz

- **Tabla responsiva** con datos organizados
- **Paginación** con navegación suave
- **Modales** para formularios y detalles
- **Estados de carga** y manejo de errores
- **Validación en tiempo real** de formularios
- **Diseño responsive** con SCSS modules

### Funcionalidades Avanzadas

- **Cache inteligente** con React Query
- **Invalidación automática** de datos tras operaciones CRUD
- **Manejo optimista** de actualizaciones
- **Formularios tipados** con validación Zod
- **Navegación fluida** entre páginas

## Instalación y Configuración

### Prerrequisitos

- Node.js (versión 18 o superior)
- pnpm (recomendado) o npm

### Instalación

```bash
# Clonar el repositorio
git clone https://github.com/frankinarvaez/labtica-tec.git
cd frontend

# Instalar dependencias
pnpm install
```

### Variables de Entorno

Crear un archivo `.env` en la raíz del proyecto:

```env
VITE_API_URL=http://localhost:8000
```

## Comandos Disponibles

```bash
# Desarrollo
pnpm dev          # Inicia el servidor de desarrollo

# Construcción
pnpm build        # Construye la aplicación para producción

# Linting
pnpm lint         # Ejecuta ESLint para revisar el código

# Preview
pnpm preview      # Vista previa de la construcción de producción
```

## Estructura del Proyecto

```
src/
├── api/              # Configuración de clientes HTTP
│   ├── client.ts     # Cliente Axios configurado
│   └── items.ts      # Endpoints para items
├── components/       # Componentes reutilizables
│   ├── ItemDetails.tsx   # Modal de detalles
│   ├── ItemForm.tsx      # Formulario CRUD
│   ├── ItemTable.tsx     # Tabla de items
│   ├── Modal.tsx         # Componente modal base
│   └── Pagination.tsx    # Navegación paginada
├── hooks/            # Custom hooks
│   └── useItems.ts   # Hook para operaciones CRUD
├── pages/            # Páginas principales
│   └── ItemsPage.tsx # Página principal de items
├── routes/           # Configuración de rutas
│   └── index.tsx     # Router principal
├── styles/           # Estilos SCSS
│   ├── *.module.scss # CSS Modules para componentes
├── types/            # Definiciones TypeScript
│   └── items.ts      # Tipos para items y API
└── utils/            # Utilidades
    └── form.ts       # Esquemas de validación Zod
```

## Uso de la Plataforma

### Navegación Principal

La aplicación se centra en la página de items (`/items`) donde se pueden realizar todas las operaciones CRUD.

### Gestión de Items

#### Ver Items

- Los items se muestran en una tabla paginada
- Cada fila muestra: ID, Nombre, Descripción, Precio y Stock
- Navegación con botones de página y scroll automático

#### Crear Item

1. Hacer clic en "Nuevo Item"
2. Completar el formulario con:
   - **Nombre**: Texto requerido (mín. 4 caracteres)
   - **Descripción**: Texto requerido (mín. 5 caracteres)
   - **Precio**: Número positivo requerido
   - **Stock**: Número entero no negativo
3. Los errores de validación se muestran en tiempo real
4. Confirmar con "Guardar"

#### Editar Item

1. Hacer clic en "Editar" en la fila del item
2. El formulario se precarga con los datos actuales
3. Modificar los campos necesarios
4. Confirmar cambios con "Actualizar"

#### Ver Detalles

1. Hacer clic en "Ver" en la fila del item
2. Se abre un modal con información completa
3. Incluye fechas de creación y actualización

#### Eliminar Item

1. Hacer clic en "Eliminar" en la fila del item
2. Confirmar la acción en el diálogo
3. El item se elimina permanentemente

### Estados de la Aplicación

- **Carga**: Spinner con mensaje informativo
- **Error**: Mensaje de error con opción de reintento
- **Vacío**: Mensaje cuando no hay items disponibles
- **Éxito**: Confirmaciones visuales de operaciones exitosas

## Configuración Técnica

### Validación de Formularios

Los formularios utilizan esquemas Zod para validación tipada:

- Nombre: String mínimo 4 caracteres
- Descripción: String mínimo 5 caracteres
- Precio: Número positivo
- Stock: Entero >= 0

### Gestión de Estado

- **React Query** maneja el cache y sincronización con el servidor
- **Invalidación automática** tras operaciones CRUD
- **Estados optimistas** para mejor UX

### Estilos

- **CSS Modules** para estilos encapsulados
- **SASS** para características avanzadas de CSS
- **Diseño responsive** adaptable a diferentes pantallas

## Integración con Backend

La aplicación consume una API REST que debe proporcionar:

- `GET /api/items` - Listado paginado
- `POST /api/items` - Crear item
- `GET /api/items/{id}` - Detalles item
- `PUT /api/items/{id}` - Actualizar item
- `DELETE /api/items/{id}` - Eliminar item

### Formato de Respuesta Esperado

```typescript
// Item individual
{
  id: number;
  name: string;
  description: string;
  price: number;
  stock: number;
  created_at?: string;
  updated_at?: string;
}

// Respuesta paginada
{
  current_page: number;
  data: Item[];
  last_page: number;
  per_page: number;
  total: number;
  // ... Campos adicionales de Laravel
}
```

## Elección de tecnica

He decidido utilizar **React con TypeScript y Vite** para el frontend, ya que TypeScript aporta tipado estático para mejorar la mantenibilidad y reducir errores en tiempo de compilación. Con Vite se obtiene un entorno de desarrollo rápido y optimizado, lo que agiliza las pruebas y la construcción del proyecto.

Para los estilos opté por **Sass**, que facilita la organización del CSS mediante variables y módulos reutilizables, garantizando un diseño **responsivo** adaptado a distintos dispositivos. Además, la integración con librerías como **React Hook Form** y **Zod** permite implementar formularios con validación clara y sencilla, alineándose con los requisitos del CRUD.

