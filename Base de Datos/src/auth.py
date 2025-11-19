from database import Database

class Auth:
    def __init__(self):
        self.db = Database()
        self.usuario_actual = None
    
    def login(self, nombre_usuario, contraseña):
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id_usuario FROM usuarios WHERE nombre_usuario = ? AND contraseña = ?",
                         (nombre_usuario, contraseña))
            resultado = cursor.fetchone()
            if resultado:
                self.usuario_actual = resultado[0]
                return True
            return False
    
    def get_usuario_actual(self):
        return self.usuario_actual