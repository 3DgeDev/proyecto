import tkinter as tk
from tkinter import ttk, messagebox
from gui.mixins import CrudMixin


class CaladerosPanel(CrudMixin):
    def __init__(self, parent, db):
        self.db = db
        self.parent = parent
        self.columns = ['id', 'nombre', 'extension', 'ubicacion']
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        header = ttk.Label(self.parent, text='Gestión de Caladeros', style='Title.TLabel')
        header.pack(pady=10)
        btn_frame = ttk.Frame(self.parent)
        btn_frame.pack(fill=tk.X, padx=10)
        ttk.Button(btn_frame, text='+ Nuevo', command=self.create).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='✏️ Editar', command=self.edit).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='🗑️ Eliminar', command=self.delete).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='🔄 Refrescar', command=self.load_data).pack(side=tk.LEFT, padx=2)
        frame, self.tree = self.setup_treeview(self.parent, self.columns, [50, 200, 120, 200])
        self.tree.bind('<Double-1>', lambda e: self.edit())

    def load_data(self):
        try:
            data = self.db.execute_query('SELECT * FROM caladeros ORDER BY id')
            self.refresh_treeview(self.tree, self.columns, data)
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def create(self):
        fields = {
            'nombre': {'label': 'Nombre'},
            'extension': {'label': 'Extensión (km²)'},
            'ubicacion': {'label': 'Ubicación'},
        }
        dialog, entries = self.show_form_dialog(self.parent, 'Nuevo Caladero', fields)
        ttk.Button(dialog, text='Guardar',
                   command=lambda: self.save_create(dialog, entries)).pack(pady=10)

    def save_create(self, dialog, entries):
        values = self.get_field_values(entries)
        if not all(values.values()):
            messagebox.showwarning('Campos requeridos', 'Todos los campos son obligatorios')
            return
        try:
            self.db.execute_query(
                'INSERT INTO caladeros (nombre, extension, ubicacion) VALUES (?, ?, ?)',
                (values['nombre'], values['extension'], values['ubicacion']),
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
            data = self.db.execute_query('SELECT * FROM caladeros WHERE id = ?', (selected,))
            if not data:
                return
            record = data[0]
        except Exception as e:
            messagebox.showerror('Error', str(e))
            return
        fields = {
            'nombre': {'label': 'Nombre'},
            'extension': {'label': 'Extensión (km²)'},
            'ubicacion': {'label': 'Ubicación'},
        }
        dialog, entries = self.show_form_dialog(self.parent, 'Editar Caladero', fields, record)
        ttk.Button(dialog, text='Guardar',
                   command=lambda: self.save_edit(dialog, entries, selected)).pack(pady=10)

    def save_edit(self, dialog, entries, record_id):
        values = self.get_field_values(entries)
        if not all(values.values()):
            messagebox.showwarning('Campos requeridos', 'Todos los campos son obligatorios')
            return
        try:
            self.db.execute_query(
                'UPDATE caladeros SET nombre=?, extension=?, ubicacion=? WHERE id=?',
                (values['nombre'], values['extension'], values['ubicacion'], record_id),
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
        if messagebox.askyesno('Confirmar', '¿Eliminar este caladero?'):
            try:
                self.db.execute_query('DELETE FROM caladeros WHERE id = ?', (selected,), fetch=False)
                self.load_data()
            except Exception as e:
                messagebox.showerror('Error', str(e))
