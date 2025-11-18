import sqlite3

def conectar():
    return sqlite3.connect("data/hospital.db")

def crear_tablas():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pacientes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            numero_paciente TEXT,
            fecha TEXT,
            nombre TEXT,
            grupo_sanguineo TEXT,
            sala TEXT,
            cama TEXT,
            responsable TEXT,
            medico TEXT,
            fecha_nacimiento TEXT,
            edad INTEGER
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS busquedas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            usuario TEXT,
            fecha_hora TEXT,
            criterio TEXT,
            valor TEXT
        )
    """)

    conn.commit()
    conn.close()
