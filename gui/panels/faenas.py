import tkinter as tk
from tkinter import ttk, messagebox
from gui.mixins import CrudMixin


class FaenasPanel(CrudMixin):
    def __init__(self, parent, db):
        self.db = db
        self.parent = parent
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        header = ttk.Label(self.parent, text='Gestión de Faenas', style='Title.TLabel')
        header.pack(pady=10)
        btn_frame = ttk.Frame(self.parent)
        btn_frame.pack(fill=tk.X, padx=10)
        ttk.Button(btn_frame, text='+ Nuevo', command=self.create).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='✏️ Editar', command=self.edit).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='🗑️ Eliminar', command=self.delete).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='🔄 Refrescar', command=self.load_data).pack(side=tk.LEFT, padx=2)
        self.display_tree_columns = ['id', 'Barco', 'Caladero', 'Especie', 'Kilos', 'Fecha Inicio', 'Fecha Fin']
        frame, self.tree = self.setup_treeview(self.parent, self.display_tree_columns,
                                                [50, 200, 200, 150, 100, 120, 120])
        self.tree.bind('<Double-1>', lambda e: self.edit())

    def load_data(self):
        try:
            data = self.db.execute_query('''
                SELECT f.*, b.nombre AS barco_nombre, c.nombre AS caladero_nombre, e.nombre AS especie_nombre
                FROM faenas f
                LEFT JOIN barcos b ON f.id_barco = b.id
                LEFT JOIN caladeros c ON f.id_caladero = c.id
                LEFT JOIN especies e ON f.id_especie = e.id
                ORDER BY f.id
            ''')
            self._data = data
            for row in self.tree.get_children():
                self.tree.delete(row)
            for r in data:
                self.tree.insert('', tk.END, values=[
                    r['id'], r['barco_nombre'], r['caladero_nombre'],
                    r['especie_nombre'], r['kilos'], r['fecha_inicio'], r['fecha_fin']
                ])
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def get_barcos(self):
        return self.db.execute_query("SELECT id, CONCAT(matricula, ' - ', nombre) AS label FROM barcos ORDER BY nombre")

    def get_caladeros(self):
        return self.db.execute_query('SELECT id, nombre AS label FROM caladeros ORDER BY nombre')

    def get_especies(self):
        return self.db.execute_query('SELECT id, nombre AS label FROM especies ORDER BY nombre')

    def create(self):
        barcos = self.get_barcos()
        caladeros = self.get_caladeros()
        especies = self.get_especies()
        self._barcos_data = barcos
        self._caladeros_data = caladeros
        self._especies_data = especies
        fields = {
            'id_barco': {'label': 'Barco', 'type': 'select', 'options': [b['label'] for b in barcos]},
            'id_caladero': {'label': 'Caladero', 'type': 'select', 'options': [c['label'] for c in caladeros]},
            'id_especie': {'label': 'Especie', 'type': 'select', 'options': [e['label'] for e in especies]},
            'kilos': {'label': 'Kilos'},
            'fecha_inicio': {'label': 'Fecha Inicio', 'type': 'date'},
            'fecha_fin': {'label': 'Fecha Fin', 'type': 'date'},
        }
        dialog, entries = self.show_form_dialog(self.parent, 'Nueva Faena', fields, width=550)
        ttk.Button(dialog, text='Guardar', command=lambda: self.save_create(dialog, entries)).pack(pady=10)

    def save_create(self, dialog, entries):
        values = self.get_field_values(entries)
        if not all(values.values()):
            messagebox.showwarning('Campos requeridos', 'Todos los campos son obligatorios')
            return
        try:
            bar_id = self._barcos_data[[b['label'] for b in self._barcos_data].index(values['id_barco'])]['id']
            cal_id = self._caladeros_data[[c['label'] for c in self._caladeros_data].index(values['id_caladero'])]['id']
            esp_id = self._especies_data[[e['label'] for e in self._especies_data].index(values['id_especie'])]['id']
            self.db.execute_query(
                'INSERT INTO faenas (id_barco, id_caladero, id_especie, kilos, fecha_inicio, fecha_fin) VALUES (?,?,?,?,?,?)',
                (bar_id, cal_id, esp_id, values['kilos'], values['fecha_inicio'], values['fecha_fin']),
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
            data = self.db.execute_query('SELECT * FROM faenas WHERE id = ?', (selected,))
            if not data:
                return
            record = data[0]
        except Exception as e:
            messagebox.showerror('Error', str(e))
            return
        barcos = self.get_barcos()
        caladeros = self.get_caladeros()
        especies = self.get_especies()
        self._barcos_data = barcos
        self._caladeros_data = caladeros
        self._especies_data = especies
        bar_label = [b['label'] for b in barcos if b['id'] == record['id_barco']]
        cal_label = [c['label'] for c in caladeros if c['id'] == record['id_caladero']]
        esp_label = [e['label'] for e in especies if e['id'] == record['id_especie']]
        record['id_barco'] = bar_label[0] if bar_label else ''
        record['id_caladero'] = cal_label[0] if cal_label else ''
        record['id_especie'] = esp_label[0] if esp_label else ''
        fields = {
            'id_barco': {'label': 'Barco', 'type': 'select', 'options': [b['label'] for b in barcos]},
            'id_caladero': {'label': 'Caladero', 'type': 'select', 'options': [c['label'] for c in caladeros]},
            'id_especie': {'label': 'Especie', 'type': 'select', 'options': [e['label'] for e in especies]},
            'kilos': {'label': 'Kilos'},
            'fecha_inicio': {'label': 'Fecha Inicio', 'type': 'date'},
            'fecha_fin': {'label': 'Fecha Fin', 'type': 'date'},
        }
        dialog, entries = self.show_form_dialog(self.parent, 'Editar Faena', fields, record, width=550)
        ttk.Button(dialog, text='Guardar', command=lambda: self.save_edit(dialog, entries, selected)).pack(pady=10)

    def save_edit(self, dialog, entries, record_id):
        values = self.get_field_values(entries)
        if not all(values.values()):
            messagebox.showwarning('Campos requeridos', 'Todos los campos son obligatorios')
            return
        try:
            bar_id = self._barcos_data[[b['label'] for b in self._barcos_data].index(values['id_barco'])]['id']
            cal_id = self._caladeros_data[[c['label'] for c in self._caladeros_data].index(values['id_caladero'])]['id']
            esp_id = self._especies_data[[e['label'] for e in self._especies_data].index(values['id_especie'])]['id']
            self.db.execute_query(
                'UPDATE faenas SET id_barco=?, id_caladero=?, id_especie=?, kilos=?, fecha_inicio=?, fecha_fin=? WHERE id=?',
                (bar_id, cal_id, esp_id, values['kilos'], values['fecha_inicio'], values['fecha_fin'], record_id),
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
        if messagebox.askyesno('Confirmar', '¿Eliminar esta faena?'):
            try:
                self.db.execute_query('DELETE FROM faenas WHERE id = ?', (selected,), fetch=False)
                self.load_data()
            except Exception as e:
                messagebox.showerror('Error', str(e))
