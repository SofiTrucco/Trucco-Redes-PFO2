from werkzeug.security import generate_password_hash, check_password_hash
from flask import Flask
from flask import request
import sqlite3


app = Flask(__name__)
DB_NAME = "usuarios.db"


def crear_tabla():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT NOT NULL,
            password TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


@app.route("/registro", methods=["POST"])
def registro():
    data = request.json
    usuario = data.get("usuario")
    password = data.get("password")

    # Validación 1: campos vacíos
    if not usuario or not password:
        return "Usuario y contraseña son obligatorios", 400

    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        # Validación 2: usuario ya existe
        cursor.execute(
            "SELECT * FROM usuarios WHERE usuario = ?",
            (usuario,)
        )
        if cursor.fetchone():
            conn.close()
            return "El usuario ya existe", 400

        # Hash
        password_hash = generate_password_hash(password)

        cursor.execute(
            "INSERT INTO usuarios (usuario, password) VALUES (?, ?)",
            (usuario, password_hash)
        )

        conn.commit()
        conn.close()

        return f"Usuario {usuario} registrado correctamente"

    except Exception as e:
        return f"Error: {e}"
    

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    usuario = data.get("usuario")
    password = data.get("password")

    # Validación 1
    if not usuario or not password:
        return "Usuario y contraseña son obligatorios", 400

    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()

        cursor.execute(
            "SELECT password FROM usuarios WHERE usuario = ?",
            (usuario,)
        )

        resultado = cursor.fetchone()
        conn.close()

        if not resultado:
            return "Usuario no encontrado", 404

        if check_password_hash(resultado[0], password):
            return f"Login exitoso. Bienvenido {usuario}"
        else:
            return "Contraseña incorrecta", 401

    except Exception as e:
        return f"Error: {e}"
    

@app.route("/tareas")
def tareas():
    return "<h1>Bienvenido al sistema de tareas</h1>"



if __name__ == "__main__":
    crear_tabla()
    app.run(debug=True)


