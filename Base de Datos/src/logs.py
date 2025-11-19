from database import Database

class Logger:
    def __init__(self):
        self.db = Database()
    
    def registrar_busqueda(self, id_usuario, id_paciente, criterio, valor):
        self.db.registrar_busqueda(id_usuario, id_paciente, criterio, valor)