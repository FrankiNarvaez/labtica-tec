#!/usr/bin/env python3
"""
Script para crear tablas e insertar datos de prueba
Análisis de Datos - Labtica TEC
"""

import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv
from datetime import datetime, date

# Cargar variables de entorno
load_dotenv()

class DatabaseSetup:
    """Clase para configurar la base de datos con tablas y datos de prueba"""
    
    def __init__(self):
        self.connection = None
        self.host = os.getenv('DB_HOST', 'localhost')
        self.database = os.getenv('DB_NAME', 'labtica')
        self.user = os.getenv('DB_USER', 'root')
        self.password = os.getenv('DB_PASSWORD', '')
        self.port = int(os.getenv('DB_PORT', 3306))
    
    def connect(self):
        """Establece conexión con MySQL (sin especificar base de datos)"""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                port=self.port
            )
            
            if self.connection.is_connected():
                print(f"Conexión exitosa a MySQL Server")
                return True
        except Error as e:
            print(f"❌ Error al conectar a MySQL: {e}")
            return False
    
    def connect_to_database(self):
        """Establece conexión con la base de datos específica"""
        try:
            self.connection = mysql.connector.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password,
                port=self.port
            )
            
            if self.connection.is_connected():
                print(f"Conexión exitosa a la base de datos '{self.database}'")
                return True
        except Error as e:
            print(f"❌ Error al conectar a la base de datos: {e}")
            return False
    
    def disconnect(self):
        """Cierra la conexión con la base de datos"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("Conexión a MySQL cerrada")
    
    def execute_query(self, query, data=None):
        """
        Ejecuta una consulta SQL
        
        Args:
            query (str): Consulta SQL a ejecutar
            data (tuple): Datos para consultas parametrizadas
            
        Returns:
            bool: True si la consulta fue exitosa
        """
        try:
            cursor = self.connection.cursor()
            if data:
                cursor.execute(query, data)
            else:
                cursor.execute(query)
            self.connection.commit()
            cursor.close()
            return True
        except Error as e:
            print(f"❌ Error al ejecutar consulta: {e}")
            print(f"Consulta: {query}")
            return False
    
    def create_database(self):
        """Crea la base de datos si no existe"""
        try:
            if not self.connect():
                return False
            
            query = f"CREATE DATABASE IF NOT EXISTS {self.database} CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
            
            if self.execute_query(query):
                print(f"Base de datos '{self.database}' creada o ya existe")
                return True
            return False
        except Exception as e:
            print(f"❌ Error inesperado al crear base de datos: {e}")
            return False
    
    def create_tables(self):
        """Crea todas las tablas necesarias"""
        
        # Definir todas las tablas
        tables = {
            'Clientes': """
                CREATE TABLE IF NOT EXISTS Clientes (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nombre VARCHAR(255) NOT NULL,
                    email VARCHAR(255) UNIQUE NOT NULL,
                    telefono VARCHAR(50),
                    fecha_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    INDEX idx_email (email)
                ) ENGINE=InnoDB CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci
            """,
            
            'Productos': """
                CREATE TABLE IF NOT EXISTS Productos (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nombre VARCHAR(255) NOT NULL,
                    precio DECIMAL(10,2) NOT NULL CHECK (precio > 0),
                    categoria VARCHAR(100),
                    stock INT DEFAULT 0,
                    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    INDEX idx_categoria (categoria)
                ) ENGINE=InnoDB CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci
            """,
            
            'Pedidos': """
                CREATE TABLE IF NOT EXISTS Pedidos (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    cliente_id INT NOT NULL,
                    fecha_pedido DATE NOT NULL,
                    estado ENUM('pendiente', 'procesando', 'enviado', 'entregado', 'cancelado') DEFAULT 'pendiente',
                    fecha_creacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (cliente_id) REFERENCES Clientes(id) ON DELETE CASCADE,
                    INDEX idx_cliente_fecha (cliente_id, fecha_pedido),
                    INDEX idx_estado (estado)
                ) ENGINE=InnoDB CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci
            """,
            
            'DetallesPedidos': """
                CREATE TABLE IF NOT EXISTS DetallesPedidos (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    pedido_id INT NOT NULL,
                    producto_id INT NOT NULL,
                    cantidad INT NOT NULL CHECK (cantidad > 0),
                    precio_unitario DECIMAL(10,2) NOT NULL,
                    subtotal DECIMAL(10,2) GENERATED ALWAYS AS (cantidad * precio_unitario) STORED,
                    FOREIGN KEY (pedido_id) REFERENCES Pedidos(id) ON DELETE CASCADE,
                    FOREIGN KEY (producto_id) REFERENCES Productos(id) ON DELETE CASCADE,
                    INDEX idx_pedido (pedido_id),
                    INDEX idx_producto (producto_id)
                ) ENGINE=InnoDB CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci
            """
        }
        
        print("Creando tablas...")
        
        for table_name, create_query in tables.items():
            if self.execute_query(create_query):
                print(f"Tabla '{table_name}' creada exitosamente")
            else:
                print(f"❌ Error al crear tabla '{table_name}'")
                return False
        
        print("🎉 Todas las tablas fueron creadas exitosamente")
        return True
    
    def insert_sample_data(self):
        """Inserta datos de prueba en todas las tablas"""
        
        print("Insertando datos de prueba...")
        
        # 1. Insertar Clientes
        clientes_data = [
            ('Juan Pérez', 'juan.perez@email.com', '+506-8888-1111'),
            ('María González', 'maria.gonzalez@email.com', '+506-8888-2222'),
            ('Carlos Rodríguez', 'carlos.rodriguez@email.com', '+506-8888-3333'),
            ('Ana Jiménez', 'ana.jimenez@email.com', '+506-8888-4444'),
            ('Luis Hernández', 'luis.hernandez@email.com', '+506-8888-5555'),
            ('Carmen Vargas', 'carmen.vargas@email.com', '+506-8888-6666'),
        ]
        
        query_clientes = "INSERT INTO Clientes (nombre, email, telefono) VALUES (%s, %s, %s)"
        
        for cliente in clientes_data:
            if self.execute_query(query_clientes, cliente):
                print(f"Cliente insertado: {cliente[0]}")
            else:
                print(f"Error al insertar cliente: {cliente[0]}")
        
        # 2. Insertar Productos
        productos_data = [
            ('Laptop HP Pavilion', 650000.00, 'Electrónicos', 10),
            ('Mouse Inalámbrico Logitech', 15000.00, 'Accesorios', 50),
            ('Teclado Mecánico', 45000.00, 'Accesorios', 25),
            ('Monitor 24" Samsung', 180000.00, 'Electrónicos', 15),
            ('Auriculares Sony', 35000.00, 'Audio', 30),
            ('Webcam HD', 25000.00, 'Accesorios', 20),
            ('SSD 1TB', 85000.00, 'Almacenamiento', 40),
            ('RAM 16GB DDR4', 120000.00, 'Componentes', 35),
        ]
        
        query_productos = "INSERT INTO Productos (nombre, precio, categoria, stock) VALUES (%s, %s, %s, %s)"
        
        for producto in productos_data:
            if self.execute_query(query_productos, producto):
                print(f"Producto insertado: {producto[0]}")
            else:
                print(f"Error al insertar producto: {producto[0]}")
        
        # 3. Insertar Pedidos
        pedidos_data = [
            (1, '2024-01-15', 'entregado'),
            (1, '2024-02-20', 'entregado'),
            (2, '2024-01-25', 'entregado'),
            (2, '2024-03-10', 'procesando'),
            (3, '2024-02-05', 'entregado'),
            (4, '2024-02-28', 'entregado'),
            (4, '2024-03-15', 'enviado'),
            (5, '2024-01-30', 'entregado'),
            (6, '2024-03-05', 'entregado'),
        ]
        
        query_pedidos = "INSERT INTO Pedidos (cliente_id, fecha_pedido, estado) VALUES (%s, %s, %s)"
        
        for pedido in pedidos_data:
            if self.execute_query(query_pedidos, pedido):
                print(f"Pedido insertado: Cliente {pedido[0]} - {pedido[1]}")
            else:
                print(f"Error al insertar pedido: Cliente {pedido[0]}")
        
        # 4. Insertar Detalles de Pedidos
        detalles_data = [
            # Pedido 1 (Juan Pérez - $665,000)
            (1, 1, 1, 650000.00),  # Laptop
            (1, 2, 1, 15000.00),   # Mouse
            
            # Pedido 2 (Juan Pérez - $250,000)
            (2, 4, 1, 180000.00),  # Monitor
            (2, 5, 2, 35000.00),   # 2 Auriculares
            
            # Pedido 3 (María González - $730,000)
            (3, 1, 1, 650000.00),  # Laptop
            (3, 3, 1, 45000.00),   # Teclado
            (3, 6, 1, 25000.00),   # Webcam
            (3, 2, 1, 15000.00),   # Mouse
            
            # Pedido 4 (María González - $205,000)
            (4, 7, 2, 85000.00),   # 2 SSD
            (4, 5, 1, 35000.00),   # Auriculares
            
            # Pedido 5 (Carlos Rodríguez - $495,000)
            (5, 4, 2, 180000.00),  # 2 Monitores
            (5, 8, 1, 120000.00),  # RAM
            (5, 2, 1, 15000.00),   # Mouse
            
            # Pedido 6 (Ana Jiménez - $85,000)
            (6, 7, 1, 85000.00),   # SSD
            
            # Pedido 7 (Ana Jiménez - $200,000)
            (7, 4, 1, 180000.00),  # Monitor
            (7, 6, 1, 25000.00),   # Webcam
            
            # Pedido 8 (Luis Hernández - $120,000)
            (8, 8, 1, 120000.00),  # RAM
            
            # Pedido 9 (Carmen Vargas - $150,000)
            (9, 3, 2, 45000.00),   # 2 Teclados
            (9, 5, 2, 35000.00),   # 2 Auriculares
        ]
        
        query_detalles = "INSERT INTO DetallesPedidos (pedido_id, producto_id, cantidad, precio_unitario) VALUES (%s, %s, %s, %s)"
        
        for detalle in detalles_data:
            if self.execute_query(query_detalles, detalle):
                print(f"Detalle insertado: Pedido {detalle[0]}, Producto {detalle[1]}")
            else:
                print(f"rror al insertar detalle: Pedido {detalle[0]}")
        
        print("🎉 Todos los datos de prueba fueron insertados exitosamente")
        return True
    
    def verify_data(self):
        """Verifica que los datos se insertaron correctamente"""
        
        print("\n🔍 Verificando datos insertados...")
        
        verification_queries = [
            ("SELECT COUNT(*) as total FROM Clientes", "Clientes"),
            ("SELECT COUNT(*) as total FROM Productos", "Productos"),
            ("SELECT COUNT(*) as total FROM Pedidos", "Pedidos"),
            ("SELECT COUNT(*) as total FROM DetallesPedidos", "Detalles de Pedidos"),
        ]
        
        try:
            cursor = self.connection.cursor()
            
            for query, table_name in verification_queries:
                cursor.execute(query)
                result = cursor.fetchone()
                print(f"{table_name}: {result[0]} registros")
            
            # Mostrar resumen de ventas por cliente
            print("\nResumen de ventas por cliente (Vista previa):")
            summary_query = """
                SELECT 
                    c.nombre,
                    COUNT(DISTINCT p.id) as pedidos,
                    SUM(dp.cantidad * dp.precio_unitario) as total_ventas
                FROM Clientes c
                LEFT JOIN Pedidos p ON c.id = p.cliente_id
                LEFT JOIN DetallesPedidos dp ON p.id = dp.pedido_id
                GROUP BY c.id, c.nombre
                ORDER BY total_ventas DESC
            """
            
            cursor.execute(summary_query)
            results = cursor.fetchall()
            
            print("-" * 60)
            for row in results:
                nombre, pedidos, total = row
                total_formatted = f"₡{total:,.2f}" if total else "₡0.00"
                print(f"{nombre:<20} | {pedidos} pedidos | {total_formatted}")
            
            cursor.close()
            
        except Error as e:
            print(f"❌ Error al verificar datos: {e}")
    
    def setup_complete_database(self):
        """Ejecuta el setup completo de la base de datos"""
        
        print("Iniciando configuración completa de la base de datos...")
        print("="*70)
        
        try:
            # 1. Crear base de datos
            if not self.create_database():
                return False
            
            # 2. Conectar a la base de datos específica
            self.disconnect()
            if not self.connect_to_database():
                return False
            
            # 3. Crear tablas
            if not self.create_tables():
                return False
            
            # 4. Insertar datos de prueba
            if not self.insert_sample_data():
                return False
            
            # 5. Verificar datos
            self.verify_data()
            
            print("\n" + "="*70)
            print("🎉 ¡CONFIGURACIÓN COMPLETADA EXITOSAMENTE!")
            print("Base de datos creada")
            print("Tablas creadas")
            print("Datos de prueba insertados")
            
            return True
            
        except Exception as e:
            print(f"❌ Error inesperado durante el setup: {e}")
            return False
        finally:
            self.disconnect()

def main():
    """Función principal"""
    
    print("CONFIGURADOR DE BASE DE DATOS - Labtica TEC")
    print("="*70)
    
    # Verificar variables de entorno
    required_vars = ['DB_HOST', 'DB_NAME', 'DB_USER']
    missing_vars = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Variables de entorno faltantes: {', '.join(missing_vars)}")
        print("Asegúrate de tener un archivo .env configurado")
        return
    
    # Crear instancia y ejecutar setup
    db_setup = DatabaseSetup()
    
    try:
        success = db_setup.setup_complete_database()
        
        if not success:
            print("\n❌ El setup no se completó correctamente")
            
    except KeyboardInterrupt:
        print("\nSetup interrumpido por el usuario")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")

if __name__ == "__main__":
    main()