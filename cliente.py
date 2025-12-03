from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# Configuración de la base de datos
def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='cruds'
    )

@app.route('/')
def index():
    return render_template('cliente.html')

# Ruta para guardar (CREATE)
@app.route('/guardar', methods=['POST'])
def guardar():
    id = request.form['id']
    nombre = request.form['nombre']
    telefono = request.form['telefono']
    direccion = request.form['direccion']
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO cliente (ID, NOMBRE, TELEFONO, DIRECCION) VALUES (%s, %s, %s, %s)", (id, nombre, telefono, direccion))
    conn.commit()
    cursor.close()
    conn.close()
    
    return redirect(url_for('index'))

# Ruta para consultar (READ)
@app.route('/consultar', methods=['POST'])
def consultar():
    id = request.form['id']
    
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True, buffered=True)
    cursor.execute("SELECT * FROM cliente WHERE ID = %s", (id,))
    registro = cursor.fetchone()
    cursor.close()
    conn.close()
    
    return render_template('cliente.html', registro=registro)

# Ruta para actualizar (UPDATE)
@app.route('/actualizar', methods=['POST'])
def actualizar():
    id = request.form['id']
    nombre = request.form['nombre']
    telefono = request.form['telefono']
    direccion = request.form['direccion']
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE cliente SET NOMBRE = %s, TELEFONO = %s, DIRECCION = %s WHERE ID = %s", (nombre, telefono, direccion, id))
    conn.commit()
    cursor.close()
    conn.close()
    
    return redirect(url_for('index'))

# Ruta para eliminar (DELETE)
@app.route('/eliminar', methods=['POST'])
def eliminar():
    id = request.form['id']
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM cliente WHERE ID = %s", (id,))
    conn.commit()
    cursor.close()
    conn.close()
    
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
