import tkinter as tk
from tkinter import ttk, messagebox
from gui.mixins import CrudMixin


class FacturasPanel(CrudMixin):
    def __init__(self, parent, db):
        self.db = db
        self.parent = parent
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        header = ttk.Label(self.parent, text='Gestión de Facturas', style='Title.TLabel')
        header.pack(pady=10)
        btn_frame = ttk.Frame(self.parent)
        btn_frame.pack(fill=tk.X, padx=10)
        ttk.Button(btn_frame, text='+ Nueva', command=self.create).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='✏️ Editar', command=self.edit).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='🗑️ Eliminar', command=self.delete).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='🔄 Refrescar', command=self.load_data).pack(side=tk.LEFT, padx=2)
        self.display_tree_columns = ['id', 'N° Factura', 'Fecha', 'Total', 'Tipo', 'Emisor', 'CIF', 'Estado']
        frame, self.tree = self.setup_treeview(self.parent, self.display_tree_columns,
                                                [50, 100, 100, 120, 100, 200, 120, 100])
        self.tree.bind('<Double-1>', lambda e: self.edit())

    def load_data(self):
        try:
            data = self.db.execute_query('''
                SELECT f.*,
                    CASE WHEN f.tipo_emisor = 'comprador' THEN c.nombre ELSE b.nombre END AS emisor_nombre
                FROM facturas f
                LEFT JOIN compradores c ON f.tipo_emisor = 'comprador' AND f.id_emisor = c.id
                LEFT JOIN barcos b ON f.tipo_emisor = 'barco' AND f.id_emisor = b.id
                ORDER BY f.id
            ''')
            for row in self.tree.get_children():
                self.tree.delete(row)
            for r in data:
                estado = r['estado'] if r['estado'] else '-'
                self.tree.insert('', tk.END, values=[
                    r['id'], r['nro_factura'], r['fecha_emision'], r['importe_total'],
                    r['tipo_emisor'], r['emisor_nombre'], r['cif'], estado
                ])
            self._data = data
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def get_compradores(self):
        return self.db.execute_query("SELECT id, CONCAT(codigo, ' - ', nombre) AS label FROM compradores ORDER BY nombre")

    def get_barcos(self):
        return self.db.execute_query("SELECT id, CONCAT(matricula, ' - ', nombre) AS label FROM barcos ORDER BY nombre")

    def get_lotes_disponibles(self):
        return self.db.execute_query('''
            SELECT l.id, l.cod_lote FROM lotes l
            WHERE l.id NOT IN (SELECT id_lote FROM facturas_lotes)
            ORDER BY l.cod_lote
        ''')

    def create(self):
        compradores = self.get_compradores()
        barcos = self.get_barcos()
        lotes = self.get_lotes_disponibles()
        self._compradores_data = compradores
        self._barcos_data = barcos
        self._lotes_data = lotes

        fields = {
            'nro_factura': {'label': 'N° Factura'},
            'fecha_emision': {'label': 'Fecha Emisión', 'type': 'date'},
            'importe_total': {'label': 'Importe Total'},
            'tipo_emisor': {'label': 'Tipo Emisor', 'type': 'enum', 'options': ['comprador', 'barco']},
            'id_emisor': {'label': 'Emisor (Comprador)', 'type': 'select', 'options': [c['label'] for c in compradores]},
            'cif': {'label': 'CIF'},
            'estado': {'label': 'Estado', 'type': 'enum', 'options': ['pendiente', 'pagado', '']},
        }
        dialog, entries = self.show_form_dialog(self.parent, 'Nueva Factura', fields, width=550)

        tipo_combo = dialog.children['!frame'].children['!combobox']
        emisor_combo = dialog.children['!frame'].children['!combobox2']
        tipo_combo.bind('<<ComboboxSelected>>',
                        lambda e: self._on_tipo_change(entries, emisor_combo, compradores, barcos))

        ttk.Button(dialog, text='Guardar',
                   command=lambda: self.save_create(dialog, entries)).pack(pady=10)

    def _on_tipo_change(self, entries, emisor_combo, compradores, barcos):
        tipo = entries['tipo_emisor'].get()
        if tipo == 'barco':
            emisor_combo['values'] = [b['label'] for b in barcos]
            entries['estado'].set('')
        else:
            emisor_combo['values'] = [c['label'] for c in compradores]

    def save_create(self, dialog, entries):
        values = self.get_field_values(entries)
        if not values.get('nro_factura') or not values.get('fecha_emision'):
            messagebox.showwarning('Campos requeridos', 'N° Factura y Fecha son obligatorios')
            return
        try:
            tipo = values['tipo_emisor']
            if tipo == 'comprador':
                emisor_id = self._compradores_data[[c['label'] for c in self._compradores_data].index(values['id_emisor'])]['id']
            else:
                emisor_id = self._barcos_data[[b['label'] for b in self._barcos_data].index(values['id_emisor'])]['id']
            estado = values['estado'] if values['estado'] else None
            self.db.execute_query(
                '''INSERT INTO facturas (nro_factura, fecha_emision, importe_total, tipo_emisor, id_emisor, cif, estado)
                   VALUES (?, ?, ?, ?, ?, ?, ?)''',
                (values['nro_factura'], values['fecha_emision'], values['importe_total'],
                 tipo, emisor_id, values['cif'], estado),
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
            data = self.db.execute_query('SELECT * FROM facturas WHERE id = ?', (selected,))
            if not data:
                return
            record = data[0]
        except Exception as e:
            messagebox.showerror('Error', str(e))
            return

        compradores = self.get_compradores()
        barcos = self.get_barcos()
        self._compradores_data = compradores
        self._barcos_data = barcos

        emisor_label = ''
        if record['tipo_emisor'] == 'comprador':
            el = [c['label'] for c in compradores if c['id'] == record['id_emisor']]
            emisor_label = el[0] if el else ''
        else:
            el = [b['label'] for b in barcos if b['id'] == record['id_emisor']]
            emisor_label = el[0] if el else ''

        record['id_emisor'] = emisor_label
        record['estado'] = record['estado'] if record['estado'] else ''

        fields = {
            'nro_factura': {'label': 'N° Factura'},
            'fecha_emision': {'label': 'Fecha Emisión', 'type': 'date'},
            'importe_total': {'label': 'Importe Total'},
            'tipo_emisor': {'label': 'Tipo Emisor', 'type': 'enum', 'options': ['comprador', 'barco']},
            'id_emisor': {'label': 'Emisor', 'type': 'select',
                          'options': [c['label'] for c in compradores] if record['tipo_emisor'] == 'comprador' else [b['label'] for b in barcos]},
            'cif': {'label': 'CIF'},
            'estado': {'label': 'Estado', 'type': 'enum', 'options': ['pendiente', 'pagado', '']},
        }
        dialog, entries = self.show_form_dialog(self.parent, 'Editar Factura', fields, record, width=550)
        tipo_combo = dialog.children['!frame'].children['!combobox']
        emisor_combo = dialog.children['!frame'].children['!combobox2']
        tipo_combo.bind('<<ComboboxSelected>>',
                        lambda e: self._on_tipo_change(entries, emisor_combo, compradores, barcos))
        ttk.Button(dialog, text='Guardar',
                   command=lambda: self.save_edit(dialog, entries, selected)).pack(pady=10)

    def save_edit(self, dialog, entries, record_id):
        values = self.get_field_values(entries)
        if not values.get('nro_factura'):
            messagebox.showwarning('Campos requeridos', 'N° Factura es obligatorio')
            return
        try:
            tipo = values['tipo_emisor']
            if tipo == 'comprador':
                emisor_id = self._compradores_data[[c['label'] for c in self._compradores_data].index(values['id_emisor'])]['id']
            else:
                emisor_id = self._barcos_data[[b['label'] for b in self._barcos_data].index(values['id_emisor'])]['id']
            estado = values['estado'] if values['estado'] else None
            self.db.execute_query(
                '''UPDATE facturas SET nro_factura=?, fecha_emision=?, importe_total=?,
                   tipo_emisor=?, id_emisor=?, cif=?, estado=? WHERE id=?''',
                (values['nro_factura'], values['fecha_emision'], values['importe_total'],
                 tipo, emisor_id, values['cif'], estado, record_id),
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
        if messagebox.askyesno('Confirmar', '¿Eliminar esta factura?'):
            try:
                self.db.execute_query('DELETE FROM facturas WHERE id = ?', (selected,), fetch=False)
                self.load_data()
            except Exception as e:
                messagebox.showerror('Error', str(e))
