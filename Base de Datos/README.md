# Sistema de Gestión del Banco de Sangre – Hospital

Este proyecto es un sistema de escritorio desarrollado en **Python, Tkinter y SQLite**, diseñado para gestionar pacientes y registros del área de Banco de Sangre de un hospital.

El sistema incluye:
- Registro de pacientes
- Registro de búsquedas realizadas por los usuarios
- Sistema de login para responsables
- Exportación de datos a Excel
- Historial de operaciones
- Base de datos local (sin conexión a red)
- Interfaz gráfica amigable con Tkinter

---

## Estructura del Proyecto

Base de Datos/
├── src/
│ ├── main.py
│ ├── ui.py
│ ├── database.py
│ ├── export_excel.py
│ ├── auth.py
│ └── logs.py
│
├── data/
│ └── hospital.db
│
├── README.md
├── requirements.txt
└── .gitignore


---

## Tecnologías Utilizadas

- **Python 3.10+**
- **Tkinter** (GUI)
- **SQLite** (Base de datos local)
- **OpenPyXL** (Exportación a Excel)
- **Git + GitHub** (Control de versiones)

---

## Instalación

1. Clonar el repositorio:

```bash
git clone https://github.com/EduardoRibera/Banco-de-Sangre.git
cd Banco-de-Sangre

Instalar dependencias:
pip install -r requirements.txt

Autores:
Vinicius Montibeller Barboza
Sergio 
Eduardo Ribera Coimbra

