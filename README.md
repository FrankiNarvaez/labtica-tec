# Labtica TEC - Proyecto Integral

Este repositorio contiene un sistema completo compuesto por múltiples componentes: análisis de datos, frontend, backend API, y plataforma Moodle.

## Componentes del Proyecto

1. **Data Analysis** - Análisis de datos con Python y MySQL
2. **Frontend** - Aplicación React con TypeScript
3. **Server (Backend)** - API REST con Laravel 12
4. **Moodle** - Plataforma de aprendizaje con Docker

## Configuración e Instalación

### Prerrequisitos Generales

Dependencias necesarias

- **Node.js** (v18 o superior) y **pnpm**
- **PHP** (v8.2 o superior) y **Composer**
- **Python** (v3.8 o superior) y **pip**
- **MySQL** (v8.0 o superior)
- **Docker** y **Docker Compose**
- **Git**

### Configuración Inicial

1. **Clonar el repositorio:**

   ```bash
   git clone https://github.com/frankinarvaez/labtica-tec.git
   cd labtica-tec
   ```

2. **Crear la base de datos necesaria:**

   ```sql
   CREATE DATABASE labtica;
   ```

## Configuración por Componente

### 1. Data Analysis

**Directorio:** `data-analysis/`

**Instalación:**

```bash
cd data-analysis/

# Crear entorno virtual
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env
```

**Configurar `.env`:**

```env
DB_HOST=localhost
DB_PORT=3306
DB_DATABASE=labtica
DB_USER=root
DB_PASSWORD=<password>
```

**Inicializar datos:**

```bash
python setup_database.py
```

**Ejecutar análisis:**

```bash
python analysis.py
```

### 2. Frontend (React + TypeScript)

**Directorio:** `frontend/`

**Instalación:**

```bash
cd frontend/

# Instalar dependencias
pnpm install
```

**Crear `.env`:**

```env
VITE_API_URL=http://localhost:8000
```

**Comandos disponibles:**

```bash
# Desarrollo
pnpm dev          # http://localhost:5173

# Construcción
pnpm build

# Vista previa de producción
pnpm preview

# Linting
pnpm lint
```

### 3. Server (Laravel Backend)

**Directorio:** `server/`

**Instalación:**

```bash
cd server/

# Instalar dependencias PHP
composer install

# Configurar Laravel
cp .env.example .env
php artisan key:generate
```

**Configurar `.env`:**

```env
DB_CONNECTION=mysql
DB_HOST=127.0.0.1
DB_PORT=3306
DB_DATABASE=labtica
DB_USERNAME=root
DB_PASSWORD=<password>
```

**Inicializar base de datos:**

```bash
php artisan migrate
php artisan db:seed --class=ItemSeeder
```

**Ejecutar servidor:**

```bash
php artisan serve  # http://localhost:8000
```

**Ejecutar tests:**

```bash
php artisan test
```

### 4. Moodle (Docker)

**Directorio:** `moodle/`

**Instalación:**

```bash
cd moodle/

# Iniciar contenedores
docker-compose up -d

# Verificar estado
docker-compose ps

# Ver logs (opcional)
docker-compose logs
```

**Acceso:**

- **URL:** <http://localhost:8080>
- **Credenciales:**
  - Usuario: Admin
  - Contraseña: Admin123!

**Comandos útiles:**

```bash
# Detener contenedores
docker-compose down

# Detener y eliminar volúmenes
docker-compose down -v

# Reiniciar servicios
docker-compose restart
```

## Documentación Detallada

Cada componente tiene su propia documentación detallada:

- **[Data Analysis README](data-analysis/README.md)** - Análisis SQL + Python
- **[Frontend README](frontend/README.md)** - React + TypeScript + Vite
- **[Server README](server/README.md)** - Laravel API + Testing
- **[Moodle README](moodle/README.md)** - Docker + Configuración
- **[Replicación de Diseño Web](design/README.md)** - HTML5 + CSS3

## Tecnologías Utilizadas

| Componente        | Tecnologías                                      |
| ----------------- | ------------------------------------------------ |
| **Frontend**      | React 19, TypeScript, Vite, React Query, SASS    |
| **Backend**       | Laravel 12, PHP 8.2+, Eloquent ORM, Pest Testing |
| **Database**      | MySQL 8.0+                                       |
| **Data Analysis** | Python 3.8+, Pandas, MySQL Connector             |
| **Moodle**        | Docker, MySQL, PHP (Containerizado)              |
| **DevTools**      | Git, Composer, pnpm, Docker Compose              |

