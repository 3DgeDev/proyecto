import tkinter as tk
from tkinter import ttk, messagebox
from gui.mixins import CrudMixin


class BarcosPanel(CrudMixin):
    def __init__(self, parent, db):
        self.db = db
        self.parent = parent
        self.columns = ['id', 'matricula', 'nombre', 'clase', 'nombre_capitan', 'armador']
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        header = ttk.Label(self.parent, text='Gestión de Barcos', style='Title.TLabel')
        header.pack(pady=10)
        btn_frame = ttk.Frame(self.parent)
        btn_frame.pack(fill=tk.X, padx=10)
        ttk.Button(btn_frame, text='+ Nuevo', command=self.create).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='✏️ Editar', command=self.edit).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='🗑️ Eliminar', command=self.delete).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='🔄 Refrescar', command=self.load_data).pack(side=tk.LEFT, padx=2)
        frame, self.tree = self.setup_treeview(self.parent, self.columns,
                                                [50, 120, 200, 150, 150, 200])
        self.tree.bind('<Double-1>', lambda e: self.edit())

    def load_data(self):
        try:
            data = self.db.execute_query('SELECT * FROM barcos ORDER BY id')
            self.refresh_treeview(self.tree, self.columns, data)
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def create(self):
        fields = {
            'matricula': {'label': 'Matrícula'},
            'nombre': {'label': 'Nombre'},
            'clase': {'label': 'Clase'},
            'nombre_capitan': {'label': 'Capitán'},
            'armador': {'label': 'Armador'},
        }
        dialog, entries = self.show_form_dialog(self.parent, 'Nuevo Barco', fields)
        ttk.Button(dialog, text='Guardar',
                   command=lambda: self.save_create(dialog, entries)).pack(pady=10)

    def save_create(self, dialog, entries):
        values = self.get_field_values(entries)
        if not all(values.values()):
            messagebox.showwarning('Campos requeridos', 'Todos los campos son obligatorios')
            return
        try:
            self.db.execute_query(
                'INSERT INTO barcos (matricula, nombre, clase, nombre_capitan, armador) VALUES (?,?,?,?,?)',
                (values['matricula'], values['nombre'], values['clase'], values['nombre_capitan'], values['armador']),
                fetch=False
            )
            dialog.destroy()
            self.load_data()
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def edit(self):
        selected = self.get_selected_id(self.tree, 'id')
        if not selected:
            return
        try:
            data = self.db.execute_query('SELECT * FROM barcos WHERE id = ?', (selected,))
            if not data:
                return
            record = data[0]
        except Exception as e:
            messagebox.showerror('Error', str(e))
            return
        fields = {
            'matricula': {'label': 'Matrícula'},
            'nombre': {'label': 'Nombre'},
            'clase': {'label': 'Clase'},
            'nombre_capitan': {'label': 'Capitán'},
            'armador': {'label': 'Armador'},
        }
        dialog, entries = self.show_form_dialog(self.parent, 'Editar Barco', fields, record)
        ttk.Button(dialog, text='Guardar',
                   command=lambda: self.save_edit(dialog, entries, selected)).pack(pady=10)

    def save_edit(self, dialog, entries, record_id):
        values = self.get_field_values(entries)
        if not all(values.values()):
            messagebox.showwarning('Campos requeridos', 'Todos los campos son obligatorios')
            return
        try:
            self.db.execute_query(
                'UPDATE barcos SET matricula=?, nombre=?, clase=?, nombre_capitan=?, armador=? WHERE id=?',
                (values['matricula'], values['nombre'], values['clase'], values['nombre_capitan'], values['armador'], record_id),
                fetch=False
            )
            dialog.destroy()
            self.load_data()
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def delete(self):
        selected = self.get_selected_id(self.tree, 'id')
        if not selected:
            return
        if messagebox.askyesno('Confirmar', '¿Eliminar este barco?'):
            try:
                self.db.execute_query('DELETE FROM barcos WHERE id = ?', (selected,), fetch=False)
                self.load_data()
            except Exception as e:
                messagebox.showerror('Error', str(e))
