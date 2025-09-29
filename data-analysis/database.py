import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv
import pandas as pd

# Cargar variables de entorno
load_dotenv()

class DatabaseConnection:
    """Clase para manejar la conexión a la base de datos MySQL"""
    
    def __init__(self):
        self.connection = None
        self.host = os.getenv('DB_HOST', 'localhost')
        self.database = os.getenv('DB_NAME', 'labtica')
        self.user = os.getenv('DB_USER', 'root')
        self.password = os.getenv('DB_PASSWORD', '')
        self.port = int(os.getenv('DB_PORT', 3306))
    
    def connect(self):
        """Establece conexión con la base de datos"""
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
            print(f"Error al conectar a MySQL: {e}")
            return False
    
    def disconnect(self):
        """Cierra la conexión con la base de datos"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("Conexión a MySQL cerrada")
    
    def execute_query(self, query):
        """
        Ejecuta una consulta SELECT y retorna los resultados como DataFrame
        
        Args:
            query (str): Consulta SQL a ejecutar
            
        Returns:
            pandas.DataFrame: Resultados de la consulta
        """
        try:
            if not self.connection or not self.connection.is_connected():
                self.connect()
            
            # Usar pandas para ejecutar la consulta y obtener DataFrame directamente
            df = pd.read_sql(query, self.connection)
            return df
            
        except Error as e:
            print(f"Error al ejecutar consulta: {e}")
            return None
        except Exception as e:
            print(f"Error inesperado: {e}")
            return None
    
    def execute_non_query(self, query):
        """
        Ejecuta consultas INSERT, UPDATE, DELETE
        
        Args:
            query (str): Consulta SQL a ejecutar
            
        Returns:
            bool: True si la consulta fue exitosa
        """
        try:
            if not self.connection or not self.connection.is_connected():
                self.connect()
            
            cursor = self.connection.cursor()
            cursor.execute(query)
            self.connection.commit()
            cursor.close()
            return True
            
        except Error as e:
            print(f"Error al ejecutar consulta: {e}")
            return False
    
    def test_connection(self):
        """Prueba la conexión a la base de datos"""
        try:
            if self.connect():
                cursor = self.connection.cursor()
                cursor.execute("SELECT 1")
                result = cursor.fetchone()
                cursor.close()
                self.disconnect()
                return result is not None
        except Error as e:
            print(f"Error en prueba de conexión: {e}")
            return False
