import sqlite3
import os
import sys
from datetime import datetime

class Database:
    def __init__(self):
        # DETERMINAR SI ESTAMOS EN EJECUTABLE O DESARROLLO
        if getattr(sys, 'frozen', False):
            # EJECUTABLE - buscar base de datos junto al .exe
            base_path = os.path.dirname(sys.executable)
            self.db_path = os.path.join(base_path, 'data', 'hospital.db')
        else:
            # DESARROLLO - usar ruta relativa
            self.db_path = "../data/hospital.db"
        
        self.init_db()
    
    def get_connection(self):
        return sqlite3.connect(self.db_path)
    
    def init_db(self):
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
        
        with self.get_connection() as conn:
            # Tabla de usuarios
            conn.execute('''CREATE TABLE IF NOT EXISTS usuarios
                         (id_usuario INTEGER PRIMARY KEY AUTOINCREMENT,
                          nombre_usuario TEXT UNIQUE NOT NULL,
                          contraseña TEXT NOT NULL)''')
            
            # Tabla de pacientes - ELIMINADA RESTRICCIÓN UNIQUE
            conn.execute('''CREATE TABLE IF NOT EXISTS pacientes
                         (id_paciente INTEGER PRIMARY KEY AUTOINCREMENT,
                          numero_paciente TEXT NOT NULL,  -- SE QUITÓ UNIQUE
                          fecha_registro DATE NOT NULL,
                          nombre_completo TEXT NOT NULL,
                          grupo_sanguineo TEXT NOT NULL,
                          sala TEXT NOT NULL,
                          cama TEXT NOT NULL,
                          responsable TEXT NOT NULL,
                          medico TEXT NOT NULL,
                          fecha_nacimiento DATE NOT NULL,
                          edad INTEGER NOT NULL)''')
            
            # Tabla de búsquedas
            conn.execute('''CREATE TABLE IF NOT EXISTS busquedas
                         (id_busqueda INTEGER PRIMARY KEY AUTOINCREMENT,
                          id_usuario INTEGER NOT NULL,
                          id_paciente INTEGER,
                          fecha_hora DATETIME NOT NULL,
                          criterio TEXT NOT NULL,
                          valor TEXT NOT NULL,
                          FOREIGN KEY (id_usuario) REFERENCES usuarios (id_usuario),
                          FOREIGN KEY (id_paciente) REFERENCES pacientes (id_paciente))''')
            
            # Insertar usuario por defecto
            try:
                conn.execute("INSERT INTO usuarios (nombre_usuario, contraseña) VALUES (?, ?)",
                           ("admin", "admin123"))
            except sqlite3.IntegrityError:
                pass
    
    # El resto de los métodos permanecen igual...
    def insert_paciente(self, paciente_data):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''INSERT INTO pacientes 
                          (numero_paciente, fecha_registro, nombre_completo, grupo_sanguineo,
                           sala, cama, responsable, medico, fecha_nacimiento, edad)
                          VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''', paciente_data)
            return cursor.lastrowid
    
    def buscar_paciente(self, criterio, valor):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            if criterio == "numero_paciente":
                cursor.execute("SELECT * FROM pacientes WHERE numero_paciente = ?", (valor,))
            elif criterio == "nombre_completo":
                cursor.execute("SELECT * FROM pacientes WHERE nombre_completo LIKE ?", (f"%{valor}%",))
            elif criterio == "fecha_nacimiento":
                cursor.execute("SELECT * FROM pacientes WHERE fecha_nacimiento = ?", (valor,))
            return cursor.fetchall()
    
    def registrar_busqueda(self, id_usuario, id_paciente, criterio, valor):
        with self.get_connection() as conn:
            conn.execute('''INSERT INTO busquedas 
                         (id_usuario, id_paciente, fecha_hora, criterio, valor)
                         VALUES (?, ?, ?, ?, ?)''',
                         (id_usuario, id_paciente, datetime.now(), criterio, valor))
    
    def obtener_historial_busquedas(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''SELECT b.fecha_hora, u.nombre_usuario, p.nombre_completo, b.criterio, b.valor
                          FROM busquedas b
                          JOIN usuarios u ON b.id_usuario = u.id_usuario
                          LEFT JOIN pacientes p ON b.id_paciente = p.id_paciente
                          ORDER BY b.fecha_hora DESC''')
            return cursor.fetchall()
    
    def obtener_todos_pacientes(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM pacientes")
            return cursor.fetchall()