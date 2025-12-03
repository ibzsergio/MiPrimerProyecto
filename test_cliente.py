import unittest
import time
from cliente import app, get_db_connection

class TestCrud1(unittest.TestCase):
    """Pruebas unitarias para el CRUD"""
    
    # ========== PRUEBA DE CONEXIÓN A LA BASE DE DATOS ==========
    def test_conexion_db(self):
        """Verificar que la conexión a la base de datos funciona"""
        conn = get_db_connection()
        self.assertIsNotNone(conn, "No se pudo conectar a la base de datos")
        conn.close()
        print("✓ Conexión a base de datos exitosa")
    
    # ========== PRUEBAS CRUD ==========
    
    # Prueba 1: CREATE - Insertar un nuevo registro
    def test_crear(self):
        """Verificar operación CREATE (guardar)"""
        app_client = app.test_client()
        response = app_client.post('/guardar', data={'id': '9001', 'nombre': 'Test', 'telefono': '1234567890', 'direccion': 'Calle Test 123'}, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        print("✓ CREATE: Registro guardado")
    
    # Prueba 2: READ - Consultar un registro existente
    def test_leer(self):
        """Verificar operación READ (consultar)"""
        app_client = app.test_client()
        app_client.post('/guardar', data={'id': '9002', 'nombre': 'Leer', 'telefono': '9876543210', 'direccion': 'Av. Lectura 456'})
        response = app_client.post('/consultar', data={'id': '9002'})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b'Leer', response.data)
        print("✓ READ: Registro consultado")
    
    # Prueba 3: UPDATE - Actualizar un registro existente
    def test_actualizar(self):
        """Verificar operación UPDATE (actualizar)"""
        app_client = app.test_client()
        app_client.post('/guardar', data={'id': '9003', 'nombre': 'Original', 'telefono': '1111111111', 'direccion': 'Calle Original 789'})
        response = app_client.post('/actualizar', data={'id': '9003', 'nombre': 'Modificado', 'telefono': '2222222222', 'direccion': 'Calle Modificada 999'}, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        print("✓ UPDATE: Registro actualizado")
    
    # Prueba 4: DELETE - Eliminar un registro existente
    def test_eliminar(self):
        """Verificar operación DELETE (eliminar)"""
        app_client = app.test_client()
        app_client.post('/guardar', data={'id': '9004', 'nombre': 'Borrar', 'telefono': '5555555555', 'direccion': 'Calle Borrar 321'})
        response = app_client.post('/eliminar', data={'id': '9004'}, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        print("✓ DELETE: Registro eliminado")
    
if __name__ == '__main__':  # Verifica si el archivo se ejecuta directamente 
    print("\n" + "="*50)  # Imprime una línea decorativa de 50 signos de igual
    print("PRUEBAS UNITARIAS - CLIENTE")  # Imprime el título del conjunto de pruebas
    print("="*50 + "\n")  # Imprime otra línea decorativa y un salto de línea
    unittest.main(verbosity=2)  # Ejecuta todas las pruebas con nivel de detalle 2 (muestra cada test)

