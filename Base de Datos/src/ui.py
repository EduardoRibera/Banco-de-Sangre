import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import sys
import os

# Configurar path para importaciones
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

try:
    from database import Database
    from auth import Auth
    from export_excel import ExportadorExcel
    from logs import Logger
except ImportError as e:
    print(f"Error de importación: {e}")
    raise

from datetime import datetime

class BloodBankUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema Banco de Sangre - Hospital")
        self.root.geometry("1000x700")
        
        self.auth = Auth()
        self.db = Database()
        self.logger = Logger()
        self.exportador = ExportadorExcel()
        
        # Aplicar modo oscuro por defecto
        self.activar_modo_oscuro()
        
        self.crear_interfaz_login()
    
    def activar_modo_oscuro(self):
        """Configurar tema oscuro por defecto"""
        self.root.configure(bg='#2b2b2b')
        self.style = ttk.Style()
        self.style.theme_use('alt')
        
        # Configurar colores para modo oscuro
        self.style.configure('.', background='#2b2b2b', foreground='white')
        self.style.configure('TFrame', background='#2b2b2b')
        self.style.configure('TLabel', background='#2b2b2b', foreground='white')
        self.style.configure('TButton', background='#404040', foreground='white')
        self.style.configure('TEntry', fieldbackground='#3b3b3b', foreground='white')
        self.style.configure('TCombobox', fieldbackground='#3b3b3b', foreground='white')
        self.style.configure('Treeview', background='#3b3b3b', foreground='white', fieldbackground='#3b3b3b')
        self.style.configure('Treeview.Heading', background='#404040', foreground='white')
        self.style.configure('TNotebook', background='#2b2b2b')
        self.style.configure('TNotebook.Tab', background='#404040', foreground='white')
    
    def crear_interfaz_login(self):
        self.limpiar_interfaz()
        
        # Frame principal para centrar
        main_frame = tk.Frame(self.root, bg='#2b2b2b')
        main_frame.pack(expand=True, fill='both')
        
        tk.Label(main_frame, text="Sistema Banco de Sangre", font=("Arial", 16), 
                bg='#2b2b2b', fg='white').pack(pady=40)
        
        frame = tk.Frame(main_frame, bg='#2b2b2b')
        frame.pack(pady=50)
        
        tk.Label(frame, text="Usuario:", bg='#2b2b2b', fg='white').grid(row=0, column=0, padx=5, pady=10)
        self.entry_usuario = tk.Entry(frame, bg='#3b3b3b', fg='white', insertbackground='white')
        self.entry_usuario.grid(row=0, column=1, padx=5, pady=10)
        self.entry_usuario.insert(0, "admin")
        
        tk.Label(frame, text="Contraseña:", bg='#2b2b2b', fg='white').grid(row=1, column=0, padx=5, pady=10)
        self.entry_contraseña = tk.Entry(frame, show="*", bg='#3b3b3b', fg='white', insertbackground='white')
        self.entry_contraseña.grid(row=1, column=1, padx=5, pady=10)
        self.entry_contraseña.insert(0, "admin123")
        
        tk.Button(frame, text="Ingresar", command=self.iniciar_sesion, 
                 bg='#404040', fg='white').grid(row=2, column=0, columnspan=2, pady=20)
        
        # Bind Enter key para login
        self.entry_contraseña.bind('<Return>', lambda event: self.iniciar_sesion())
    
    def iniciar_sesion(self):
        usuario = self.entry_usuario.get()
        contraseña = self.entry_contraseña.get()
        
        if not usuario or not contraseña:
            messagebox.showwarning("Advertencia", "Por favor complete ambos campos")
            return
            
        if self.auth.login(usuario, contraseña):
            self.crear_interfaz_principal()
        else:
            messagebox.showerror("Error", "Credenciales incorrectas")
    
    def crear_interfaz_principal(self):
        self.limpiar_interfaz()
        
        # Menú superior
        menubar = tk.Menu(self.root, bg='#404040', fg='white')
        self.root.config(menu=menubar)
        
        menu_archivo = tk.Menu(menubar, tearoff=0, bg='#404040', fg='white')
        menubar.add_cascade(label="Archivo", menu=menu_archivo)
        menu_archivo.add_command(label="Exportar pacientes a Excel", command=self.exportar_pacientes)
        menu_archivo.add_command(label="Exportar historial a Excel", command=self.exportar_historial)
        menu_archivo.add_separator()
        menu_archivo.add_command(label="Cerrar sesión", command=self.crear_interfaz_login)
        menu_archivo.add_command(label="Salir", command=self.salir_aplicacion)
        
        # Notebook (pestañas)
        notebook = ttk.Notebook(self.root)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Pestaña de registro
        frame_registro = ttk.Frame(notebook)
        notebook.add(frame_registro, text="Registrar Paciente")
        self.crear_formulario_registro(frame_registro)
        
        # Pestaña de búsqueda
        frame_busqueda = ttk.Frame(notebook)
        notebook.add(frame_busqueda, text="Buscar Paciente")
        self.crear_interfaz_busqueda(frame_busqueda)
        
        # Pestaña de historial
        frame_historial = ttk.Frame(notebook)
        notebook.add(frame_historial, text="Historial de Búsquedas")
        self.crear_interfaz_historial(frame_historial)
    
    def salir_aplicacion(self):
        if messagebox.askokcancel("Salir", "¿Está seguro de que desea salir?"):
            self.root.quit()
            self.root.destroy()
    
    def crear_formulario_registro(self, parent):
        # Frame principal
        main_frame = ttk.Frame(parent)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        campos = [
            ("Número de Paciente:", "entry_numero"),
            ("Nombre Completo:", "entry_nombre"),
            ("Grupo Sanguíneo:", "combo_grupo"),
            ("Sala:", "entry_sala"),
            ("Cama:", "entry_cama"),
            ("Médico:", "entry_medico"),
            ("Fecha Nacimiento (DD-MM-AAAA):", "entry_nacimiento"),  # CAMBIADO FORMATO
            ("Edad:", "entry_edad")
        ]
        
        self.widgets_registro = {}
        for i, (label, key) in enumerate(campos):
            ttk.Label(main_frame, text=label).grid(row=i, column=0, sticky='e', padx=5, pady=8)
            if key == "combo_grupo":
                widget = ttk.Combobox(main_frame, values=["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"], 
                                    state="readonly")  # SOLO LECTURA
                widget.set("A+")
            else:
                widget = ttk.Entry(main_frame)
            widget.grid(row=i, column=1, padx=5, pady=8, sticky='ew')
            self.widgets_registro[key] = widget
        
        # Configurar grid weights
        main_frame.grid_columnconfigure(1, weight=1)
        
        ttk.Button(main_frame, text="Registrar Paciente", command=self.registrar_paciente).grid(
            row=len(campos), column=0, columnspan=2, pady=20)
    
    def crear_interfaz_busqueda(self, parent):
        # Frame de controles de búsqueda
        frame_controles = ttk.Frame(parent)
        frame_controles.pack(fill='x', padx=10, pady=10)
        
        ttk.Label(frame_controles, text="Criterio de Búsqueda:").grid(row=0, column=0, padx=5, pady=5)
        self.criterio_busqueda = ttk.Combobox(frame_controles, 
                                            values=["Número Paciente", "Nombre Completo", "Fecha Nacimiento"],
                                            state="readonly")  # SOLO LECTURA
        self.criterio_busqueda.grid(row=0, column=1, padx=5, pady=5)
        self.criterio_busqueda.set("Número Paciente")
        
        ttk.Label(frame_controles, text="Valor:").grid(row=1, column=0, padx=5, pady=5)
        self.valor_busqueda = ttk.Entry(frame_controles)
        self.valor_busqueda.grid(row=1, column=1, padx=5, pady=5, sticky='ew')
        
        ttk.Button(frame_controles, text="Buscar", command=self.buscar_paciente).grid(
            row=2, column=0, columnspan=2, pady=10)
        
        frame_controles.grid_columnconfigure(1, weight=1)
        
        # Frame de resultados
        frame_resultados = ttk.Frame(parent)
        frame_resultados.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Treeview para resultados - SIN COLUMNA ID
        columns = ("Número", "Fecha Registro", "Nombre", "Grupo", "Sala", "Cama", "Médico", "Fecha Nacimiento", "Edad")
        self.tree_busqueda = ttk.Treeview(frame_resultados, columns=columns, show='headings')
        
        # Configurar columnas con ordenamiento
        column_widths = {
            "Número": 80, "Fecha Registro": 100, 
            "Nombre": 150, "Grupo": 80, "Sala": 80, 
            "Cama": 80, "Médico": 120, "Fecha Nacimiento": 120, "Edad": 50
        }
        
        for col in columns:
            self.tree_busqueda.heading(col, text=col, command=lambda c=col: self.ordenar_treeview(self.tree_busqueda, c, False))
            self.tree_busqueda.column(col, width=column_widths.get(col, 100))
        
        # Scrollbar para treeview
        scrollbar = ttk.Scrollbar(frame_resultados, orient="vertical", command=self.tree_busqueda.yview)
        self.tree_busqueda.configure(yscrollcommand=scrollbar.set)
        
        self.tree_busqueda.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
    
    def crear_interfaz_historial(self, parent):
        main_frame = ttk.Frame(parent)
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Botón para actualizar
        ttk.Button(main_frame, text="Actualizar Historial", command=self.actualizar_historial).pack(pady=5)
        
        # Treeview para historial
        columns = ("Fecha-Hora", "Usuario", "Paciente", "Criterio", "Valor Buscado")
        self.tree_historial = ttk.Treeview(main_frame, columns=columns, show='headings')
        
        for col in columns:
            self.tree_historial.heading(col, text=col, command=lambda c=col: self.ordenar_treeview(self.tree_historial, c, False))
            self.tree_historial.column(col, width=120)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=self.tree_historial.yview)
        self.tree_historial.configure(yscrollcommand=scrollbar.set)
        
        self.tree_historial.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        self.actualizar_historial()
    
    def ordenar_treeview(self, tree, col, reverse):
        """Función para ordenar treeview al hacer clic en el encabezado"""
        try:
            # Obtener todos los elementos
            l = [(tree.set(k, col), k) for k in tree.get_children('')]
            
            # Intentar ordenar como números si es posible
            try:
                l.sort(key=lambda t: float(t[0]) if t[0].replace('.','').isdigit() else t[0], reverse=reverse)
            except:
                l.sort(reverse=reverse)
            
            # Reordenar items
            for index, (val, k) in enumerate(l):
                tree.move(k, '', index)
            
            # Cambiar dirección para siguiente clic
            tree.heading(col, command=lambda: self.ordenar_treeview(tree, col, not reverse))
        except Exception as e:
            print(f"Error al ordenar: {e}")
    
    def limpiar_interfaz(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def convertir_fecha(self, fecha_str):
        """Convertir fecha de DD-MM-AAAA a AAAA-MM-DD"""
        try:
            partes = fecha_str.split('-')
            if len(partes) == 3:
                dia, mes, anio = partes
                return f"{anio}-{mes}-{dia}"
        except:
            pass
        return fecha_str  # Si hay error, devolver original
    
    def registrar_paciente(self):
        try:
            # Validar campos obligatorios
            if not all([
                self.widgets_registro["entry_numero"].get(),
                self.widgets_registro["entry_nombre"].get(),
                self.widgets_registro["entry_sala"].get(),
                self.widgets_registro["entry_cama"].get(),
                self.widgets_registro["entry_medico"].get(),
                self.widgets_registro["entry_nacimiento"].get(),
                self.widgets_registro["entry_edad"].get()
            ]):
                messagebox.showerror("Error", "Todos los campos son obligatorios")
                return
            
            # Convertir fecha al formato de base de datos
            fecha_nacimiento = self.convertir_fecha(self.widgets_registro["entry_nacimiento"].get())
            
            paciente_data = (
                self.widgets_registro["entry_numero"].get(),
                datetime.now().strftime("%Y-%m-%d"),
                self.widgets_registro["entry_nombre"].get(),
                self.widgets_registro["combo_grupo"].get(),
                self.widgets_registro["entry_sala"].get(),
                self.widgets_registro["entry_cama"].get(),
                "admin",
                self.widgets_registro["entry_medico"].get(),
                fecha_nacimiento,  # Fecha convertida
                int(self.widgets_registro["entry_edad"].get())
            )
            
            self.db.insert_paciente(paciente_data)
            messagebox.showinfo("Éxito", "Paciente registrado correctamente")
            
            # Limpiar campos
            for widget in self.widgets_registro.values():
                if isinstance(widget, ttk.Entry):
                    widget.delete(0, tk.END)
                elif isinstance(widget, ttk.Combobox):
                    widget.set("A+")
                    
        except ValueError:
            messagebox.showerror("Error", "La edad debe ser un número válido")
        except Exception as e:
            messagebox.showerror("Error", f"Error al registrar paciente: {str(e)}")
    
    def buscar_paciente(self):
        criterio_map = {
            "Número Paciente": "numero_paciente",
            "Nombre Completo": "nombre_completo", 
            "Fecha Nacimiento": "fecha_nacimiento"
        }
        
        criterio = criterio_map.get(self.criterio_busqueda.get())
        valor = self.valor_busqueda.get()
        
        if not criterio or not valor:
            messagebox.showwarning("Advertencia", "Complete ambos campos")
            return
        
        # Convertir fecha si es necesario
        if criterio == "fecha_nacimiento":
            valor = self.convertir_fecha(valor)
        
        resultados = self.db.buscar_paciente(criterio, valor)
        
        # Limpiar treeview
        for item in self.tree_busqueda.get_children():
            self.tree_busqueda.delete(item)
        
        # Mostrar resultados - OMITIR EL ID (primer campo)
        for resultado in resultados:
            self.tree_busqueda.insert("", "end", values=resultado[1:])  # Saltar el ID
        
        # Registrar búsqueda
        if resultados:
            id_paciente = resultados[0][0]
        else:
            id_paciente = None
        
        self.logger.registrar_busqueda(self.auth.get_usuario_actual(), id_paciente, criterio, valor)
        
        if not resultados:
            messagebox.showinfo("Búsqueda", "No se encontraron pacientes con los criterios especificados")
    
    def actualizar_historial(self):
        for item in self.tree_historial.get_children():
            self.tree_historial.delete(item)
        
        historial = self.db.obtener_historial_busquedas()
        for registro in historial:
            self.tree_historial.insert("", "end", values=registro)
    
    def exportar_pacientes(self):
        ruta = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
            title="Exportar pacientes a Excel"
        )
        if ruta:
            try:
                self.exportador.exportar_pacientes(ruta)
                messagebox.showinfo("Éxito", f"Datos exportados correctamente a:\n{ruta}")
            except Exception as e:
                messagebox.showerror("Error", f"Error al exportar: {str(e)}")
    
    def exportar_historial(self):
        ruta = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
            title="Exportar historial a Excel"
        )
        if ruta:
            try:
                self.exportador.exportar_historial(ruta)
                messagebox.showinfo("Éxito", f"Historial exportado correctamente a:\n{ruta}")
            except Exception as e:
                messagebox.showerror("Error", f"Error al exportar: {str(e)}")