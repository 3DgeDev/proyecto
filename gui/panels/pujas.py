import tkinter as tk
from tkinter import ttk, messagebox
from gui.mixins import CrudMixin


class PujasPanel(CrudMixin):
    def __init__(self, parent, db):
        self.db = db
        self.parent = parent
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        header = ttk.Label(self.parent, text='Gestión de Pujas', style='Title.TLabel')
        header.pack(pady=10)
        btn_frame = ttk.Frame(self.parent)
        btn_frame.pack(fill=tk.X, padx=10)
        ttk.Button(btn_frame, text='+ Nueva', command=self.create).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='✏️ Editar', command=self.edit).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='🗑️ Eliminar', command=self.delete).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='🔄 Refrescar', command=self.load_data).pack(side=tk.LEFT, padx=2)
        self.display_tree_columns = ['id', 'Lote', 'Comprador', 'Precio Kilo', 'Precio Total', 'Adjudicado']
        frame, self.tree = self.setup_treeview(self.parent, self.display_tree_columns,
                                                [50, 150, 200, 120, 120, 100])
        self.tree.bind('<Double-1>', lambda e: self.edit())

    def load_data(self):
        try:
            data = self.db.execute_query('''
                SELECT p.*, l.cod_lote, c.nombre AS comprador_nombre
                FROM pujas p
                LEFT JOIN lotes l ON p.id_lote = l.id
                LEFT JOIN compradores c ON p.id_comprador = c.id
                ORDER BY p.id
            ''')
            for row in self.tree.get_children():
                self.tree.delete(row)
            for r in data:
                adj = 'Sí' if r['adjudicado'] else 'No'
                self.tree.insert('', tk.END, values=[
                    r['id'], r['cod_lote'], r['comprador_nombre'],
                    r['precio_compra_kilo'], r['precio_total_adjudicacion'], adj
                ])
            self._data = data
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def get_lotes(self):
        return self.db.execute_query('SELECT id, cod_lote AS label FROM lotes ORDER BY cod_lote')

    def get_compradores(self):
        return self.db.execute_query("SELECT id, CONCAT(codigo, ' - ', nombre) AS label FROM compradores ORDER BY nombre")

    def create(self):
        lotes = self.get_lotes()
        compradores = self.get_compradores()
        self._lotes_data = lotes
        self._compradores_data = compradores
        fields = {
            'id_lote': {'label': 'Lote', 'type': 'select', 'options': [l['label'] for l in lotes]},
            'id_comprador': {'label': 'Comprador', 'type': 'select', 'options': [c['label'] for c in compradores]},
            'precio_compra_kilo': {'label': 'Precio Compra Kilo'},
            'precio_total_adjudicacion': {'label': 'Precio Total Adjudicación'},
            'adjudicado': {'label': 'Adjudicado', 'type': 'enum', 'options': ['0', '1']},
        }
        dialog, entries = self.show_form_dialog(self.parent, 'Nueva Puja', fields, width=550)
        ttk.Button(dialog, text='Guardar', command=lambda: self.save_create(dialog, entries)).pack(pady=10)

    def save_create(self, dialog, entries):
        values = self.get_field_values(entries)
        if not all(values.values()):
            messagebox.showwarning('Campos requeridos', 'Todos los campos son obligatorios')
            return
        try:
            lot_id = self._lotes_data[[l['label'] for l in self._lotes_data].index(values['id_lote'])]['id']
            cmp_id = self._compradores_data[[c['label'] for c in self._compradores_data].index(values['id_comprador'])]['id']
            self.db.execute_query(
                '''INSERT INTO pujas (id_lote, id_comprador, precio_compra_kilo, precio_total_adjudicacion, adjudicado)
                   VALUES (?, ?, ?, ?, ?)''',
                (lot_id, cmp_id, values['precio_compra_kilo'], values['precio_total_adjudicacion'], values['adjudicado']),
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
            data = self.db.execute_query('SELECT * FROM pujas WHERE id = ?', (selected,))
            if not data:
                return
            record = data[0]
        except Exception as e:
            messagebox.showerror('Error', str(e))
            return
        lotes = self.get_lotes()
        compradores = self.get_compradores()
        self._lotes_data = lotes
        self._compradores_data = compradores
        lot_label = [l['label'] for l in lotes if l['id'] == record['id_lote']]
        cmp_label = [c['label'] for c in compradores if c['id'] == record['id_comprador']]
        record['id_lote'] = lot_label[0] if lot_label else ''
        record['id_comprador'] = cmp_label[0] if cmp_label else ''
        record['adjudicado'] = str(record['adjudicado'])
        fields = {
            'id_lote': {'label': 'Lote', 'type': 'select', 'options': [l['label'] for l in lotes]},
            'id_comprador': {'label': 'Comprador', 'type': 'select', 'options': [c['label'] for c in compradores]},
            'precio_compra_kilo': {'label': 'Precio Compra Kilo'},
            'precio_total_adjudicacion': {'label': 'Precio Total Adjudicación'},
            'adjudicado': {'label': 'Adjudicado', 'type': 'enum', 'options': ['0', '1']},
        }
        dialog, entries = self.show_form_dialog(self.parent, 'Editar Puja', fields, record, width=550)
        ttk.Button(dialog, text='Guardar', command=lambda: self.save_edit(dialog, entries, selected)).pack(pady=10)

    def save_edit(self, dialog, entries, record_id):
        values = self.get_field_values(entries)
        if not all(values.values()):
            messagebox.showwarning('Campos requeridos', 'Todos los campos son obligatorios')
            return
        try:
            lot_id = self._lotes_data[[l['label'] for l in self._lotes_data].index(values['id_lote'])]['id']
            cmp_id = self._compradores_data[[c['label'] for c in self._compradores_data].index(values['id_comprador'])]['id']
            self.db.execute_query(
                '''UPDATE pujas SET id_lote=?, id_comprador=?, precio_compra_kilo=?,
                   precio_total_adjudicacion=?, adjudicado=? WHERE id=?''',
                (lot_id, cmp_id, values['precio_compra_kilo'], values['precio_total_adjudicacion'],
                 values['adjudicado'], record_id),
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
        if messagebox.askyesno('Confirmar', '¿Eliminar esta puja?'):
            try:
                self.db.execute_query('DELETE FROM pujas WHERE id = ?', (selected,), fetch=False)
                self.load_data()
            except Exception as e:
                messagebox.showerror('Error', str(e))
