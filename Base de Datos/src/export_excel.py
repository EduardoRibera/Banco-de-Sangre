import pandas as pd
from datetime import datetime
from database import Database

class ExportadorExcel:
    def __init__(self):
        self.db = Database()
    
    def exportar_pacientes(self, ruta_archivo):
        pacientes = self.db.obtener_todos_pacientes()
        df = pd.DataFrame(pacientes, columns=[
            'ID', 'Número Paciente', 'Fecha Registro', 'Nombre Completo',
            'Grupo Sanguíneo', 'Sala', 'Cama', 'Responsable', 'Médico',
            'Fecha Nacimiento', 'Edad'
        ])
        df.to_excel(ruta_archivo, index=False)
    
    def exportar_historial(self, ruta_archivo):
        historial = self.db.obtener_historial_busquedas()
        df = pd.DataFrame(historial, columns=[
            'Fecha-Hora', 'Usuario', 'Paciente', 'Criterio', 'Valor Buscado'
        ])
        df.to_excel(ruta_archivo, index=False)