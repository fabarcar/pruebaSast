import sqlite3
import os

ruta = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(ruta, "sistema.db")

conexion = sqlite3.connect(db_path)
cursor = conexion.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY,
        username TEXT,
        password TEXT
    )
""")

cursor.execute("SELECT * FROM usuarios WHERE username = 'admin'")
if not cursor.fetchone():
    cursor.execute("INSERT INTO usuarios (username, password) VALUES ('admin', 'Test1234')")
    conexion.commit()

username = input("Username: ")
password = input("Password: ")

query = "SELECT * FROM usuarios WHERE username = '" + username + "' AND password = '" + password + "'"

cursor.execute(query)
resultado = cursor.fetchone()

if resultado:
    print("Bienvenido al sistema")
else:
    print("Credenciales incorrectas")
