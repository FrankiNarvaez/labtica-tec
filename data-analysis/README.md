# Análisis de Datos - Labtica TEC

Este proyecto realiza análisis de datos SQL + Python para generar reportes de clientes y pedidos.

## Descripción

El sistema ejecuta las siguientes tareas:

### Tarea SQL

- **Consulta**: Reporte por cliente con valor total de pedidos
- **Tablas**: Clientes, Pedidos, Productos, DetallesPedidos
- **Columnas**: Nombre Cliente, Email Cliente, Valor Total del Pedido

### Tarea Python

- Ejecutar la consulta SQL
- Calcular el **promedio** del valor total de pedidos
- Obtener el **top 3** clientes por valor total

## Instalación

1. **Clonar y navegar al directorio**:

```bash
git clone https://github.com/frankinarvaez/labtica-tec.git
cd data-analysis/
```

2. **Crear entorno virtual** (recomendado):

```bash
python -m venv venv
source venv/bin/activate
```

3. **Instalar dependencias**:

```bash
pip install -r requirements.txt
```

4. **Configurar base de datos**:

```bash
cp .env.example .env
```

Edita el archivo `.env` con tus credenciales de MySQL.

5. **Crear base de datos y datos de prueba**:

```bash
python setup_database.py
```

Este script creará automáticamente la base de datos, todas las tablas y datos de prueba.

## Estructura de Base de Datos

El sistema espera las siguientes tablas:

```sql
-- Tabla Clientes
CREATE TABLE Clientes (
    id INT PRIMARY KEY,
    nombre VARCHAR(255),
    email VARCHAR(255),
    telefono VARCHAR(50)
);

-- Tabla Pedidos
CREATE TABLE Pedidos (
    id INT PRIMARY KEY,
    cliente_id INT,
    fecha_pedido DATE,
    FOREIGN KEY (cliente_id) REFERENCES Clientes(id)
);

-- Tabla Productos
CREATE TABLE Productos (
    id INT PRIMARY KEY,
    nombre VARCHAR(255),
    precio DECIMAL(10,2)
);

-- Tabla DetallesPedidos
CREATE TABLE DetallesPedidos (
    id INT PRIMARY KEY,
    pedido_id INT,
    producto_id INT,
    cantidad INT,
    FOREIGN KEY (pedido_id) REFERENCES Pedidos(id),
    FOREIGN KEY (producto_id) REFERENCES Productos(id)
);
```

## Uso

### Configuración inicial (solo primera vez)

```bash
python setup_database.py
```

### Ejecutar análisis completo

```bash
python analysis.py
```

### Usar desde código Python

```python
from analysis import DataAnalysis

# Crear instancia
analysis = DataAnalysis()

# Ejecutar análisis completo
analysis.run_complete_analysis()

# O ejecutar pasos individuales
report = analysis.execute_client_report()
average = analysis.calculate_average_order_value()
top_3 = analysis.get_top_3_clients()
```

## Salida Esperada

El programa genera:

1. **Reporte por cliente** con formato:

```
Nombre Cliente    | Email Cliente         | Valor Total
John Doe          | john@ejemplo.com      |    500.00
Jane Smith        | jane@ejemplo.com      |    300.00
```

2. **Estadísticas**:
   - Promedio del valor total de pedidos
   - Top 3 clientes por valor total
   - Total de ventas

3. **Archivo CSV**: `reporte_clientes.csv` con todos los datos

## Configuración

### Variables de entorno (.env)

```bash
DB_HOST=localhost
DB_PORT=3306
DB_DATABASE=labtica
DB_USER=root
DB_PASSWORD=password
```

### Dependencias (requirements.txt)

- `pandas`: Análisis de datos
- `mysql-connector-python`: Conexión a MySQL
- `python-dotenv`: Manejo de variables de entorno

## Solución de problemas

### Error de conexión

1. Verificar que MySQL esté ejecutándose
2. Comprobar credenciales en `.env`
3. Verificar que la base de datos existe

### Error de consulta

1. Verificar que las tablas existen
2. Comprobar que hay datos en las tablas
3. Verificar relaciones entre tablas (claves foráneas)

## Datos de Prueba

El archivo `setup_database.py` incluye datos de prueba completos:

### Clientes (6 registros)

- Juan Pérez, María González, Carlos Rodríguez, Ana Jiménez, Luis Hernández, Carmen Vargas

### Productos (8 categorías)

- Electrónicos: Laptop HP, Monitor Samsung
- Accesorios: Mouse, Teclado, Webcam
- Audio: Auriculares Sony
- Almacenamiento: SSD 1TB
- Componentes: RAM 16GB DDR4

### Pedidos y Ventas

- **Top cliente**: María González (₡935,000 en 2 pedidos)
- **Segundo lugar**: Juan Pérez (₡915,000 en 2 pedidos)
- **Tercer lugar**: Carlos Rodríguez (₡495,000 en 1 pedido)
- **Total general**: ₡2,350,000 en ventas

## Estructura del proyecto

```
data-analysis/
├── analysis.py          # Análisis principal
├── database.py          # Conexión a base de datos
├── setup_database.py    # Creación de tablas y datos de prueba
├── requirements.txt     # Dependencias
├── .env.example        # Configuración de ejemplo
├── .env               # Configuración (no incluir en git)
└── README.md          # Esta documentación
```

