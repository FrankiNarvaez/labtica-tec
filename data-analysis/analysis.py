import pandas as pd
from database import DatabaseConnection
import numpy as np

class DataAnalysis:
    """Clase para realizar análisis de datos de pedidos y clientes"""
    
    def __init__(self):
        self.db = DatabaseConnection()
        self.client_report = None
    
    def get_client_report_query(self):
        """
        Consulta SQL para obtener reporte por cliente con valor total de pedidos
        
        Returns:
            str: Consulta SQL
        """
        query = """
        SELECT 
            c.nombre AS "Nombre Cliente",
            c.email AS "Email Cliente",
            SUM(dp.cantidad * p.precio) AS "Valor Total del Pedido"
        FROM 
            Clientes c
        INNER JOIN 
            Pedidos pd ON c.id = pd.cliente_id
        INNER JOIN 
            DetallesPedidos dp ON pd.id = dp.pedido_id
        INNER JOIN 
            Productos p ON dp.producto_id = p.id
        GROUP BY 
            c.id, c.nombre, c.email
        ORDER BY 
            "Valor Total del Pedido" DESC;
        """
        return query
    
    def execute_client_report(self):
        """
        Ejecuta la consulta del reporte por cliente
        
        Returns:
            pandas.DataFrame: DataFrame con el reporte por cliente
        """
        try:
            query = self.get_client_report_query()
            self.client_report = self.db.execute_query(query)
            
            if self.client_report is not None:
                print("Reporte por cliente ejecutado exitosamente")
                print(f"Total de clientes encontrados: {len(self.client_report)}")
                return self.client_report
            else:
                print("❌ Error al ejecutar el reporte por cliente")
                return None
                
        except Exception as e:
            print(f"❌ Error inesperado al ejecutar reporte: {e}")
            return None
    
    def calculate_average_order_value(self):
        """
        Calcula el promedio del valor total de pedidos
        
        Returns:
            float: Promedio del valor total de pedidos
        """
        if self.client_report is None:
            print("Primero debe ejecutar el reporte por cliente")
            return None
        
        try:
            average = self.client_report['Valor Total del Pedido'].mean()
            print(f"Promedio del valor total de pedidos: ${average:.2f}")
            return average
        except Exception as e:
            print(f"❌ Error al calcular promedio: {e}")
            return None
    
    def get_top_3_clients(self):
        """
        Obtiene los top 3 clientes por valor total
        
        Returns:
            pandas.DataFrame: DataFrame con los top 3 clientes
        """
        if self.client_report is None:
            print("Primero debe ejecutar el reporte por cliente")
            return None
        
        try:
            top_3 = self.client_report.head(3)
            print("Top 3 clientes por valor total:")
            print("-" * 50)
            for idx, row in top_3.iterrows():
                print(f"{idx + 1}. {row['Nombre Cliente']} - ${row['Valor Total del Pedido']:.2f}")
            
            return top_3
        except Exception as e:
            print(f"❌ Error al obtener top 3 clientes: {e}")
            return None
    
    def display_full_report(self):
        """Muestra el reporte completo formateado"""
        if self.client_report is None:
            print("Primero debe ejecutar el reporte por cliente")
            return
        
        print("\n" + "="*80)
        print("REPORTE COMPLETO POR CLIENTE")
        print("="*80)
        
        # Mostrar todos los clientes
        for idx, row in self.client_report.iterrows():
            print(f"{row['Nombre Cliente']:<20} | {row['Email Cliente']:<25} | ${row['Valor Total del Pedido']:>8.2f}")
        
        print("-" * 80)
        
        # Estadísticas adicionales
        total_sales = self.client_report['Valor Total del Pedido'].sum()
        max_order = self.client_report['Valor Total del Pedido'].max()
        min_order = self.client_report['Valor Total del Pedido'].min()
        
        print(f"Total de ventas: ${total_sales:.2f}")
        print(f"Promedio por cliente: ${self.client_report['Valor Total del Pedido'].mean():.2f}")
        print(f"Mayor pedido: ${max_order:.2f}")
        print(f"Menor pedido: ${min_order:.2f}")
    
    def export_to_csv(self, filename="reporte_clientes.csv"):
        """
        Exporta el reporte a un archivo CSV
        
        Args:
            filename (str): Nombre del archivo CSV
        """
        if self.client_report is None:
            print("Primero debe ejecutar el reporte por cliente")
            return False
        
        try:
            self.client_report.to_csv(filename, index=False, encoding='utf-8')
            print(f"Reporte exportado a '{filename}'")
            return True
        except Exception as e:
            print(f"❌ Error al exportar: {e}")
            return False
    
    def run_complete_analysis(self):
        """Ejecuta el análisis completo según los requerimientos"""
        print("Iniciando análisis completo de datos...")
        print("="*60)
        
        # 1. Ejecutar consulta SQL
        print("\nEjecutando consulta SQL...")
        report = self.execute_client_report()
        
        if report is None:
            print("❌ No se pudo completar el análisis")
            return
        
        # 2. Calcular promedio
        print("\nCalculando promedio del valor total...")
        average = self.calculate_average_order_value()
        
        # 3. Obtener top 3 clientes
        print("\nObteniendo top 3 clientes...")
        top_3 = self.get_top_3_clients()
        
        # 4. Mostrar reporte completo
        print("\nMostrando reporte completo...")
        self.display_full_report()
        
        # 5. Exportar a CSV (opcional)
        print("\nExportando reporte...")
        self.export_to_csv()
        
        print("\nAnálisis completo finalizado!")
        
        # Cerrar conexión
        self.db.disconnect()

def main():
    """Función principal para ejecutar el análisis"""
    try:
        # Crear instancia del análisis
        analysis = DataAnalysis()
        
        # Probar conexión
        print("Probando conexión a la base de datos...")
        if not analysis.db.test_connection():
            print("❌ No se pudo conectar a la base de datos")
            print("Asegúrate de:")
            print("   - Tener un archivo .env con las credenciales correctas")
            print("   - Que el servidor MySQL esté ejecutándose")
            print("   - Que la base de datos y tablas existan")
            return
        
        print("Conexión exitosa!")
        
        # Ejecutar análisis completo
        analysis.run_complete_analysis()
        
    except KeyboardInterrupt:
        print("\nAnálisis interrumpido por el usuario")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")

if __name__ == "__main__":
    main()
