import tkinter as tk
from tkinter import ttk, messagebox
from gui.mixins import CrudMixin


class PagosPanel(CrudMixin):
    def __init__(self, parent, db):
        self.db = db
        self.parent = parent
        self.notebook = ttk.Notebook(parent)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.compradores_frame = ttk.Frame(self.notebook)
        self.barcos_frame = ttk.Frame(self.notebook)
        self.notebook.add(self.compradores_frame, text='Pagos de Compradores')
        self.notebook.add(self.barcos_frame, text='Pagos a Barcos')

        self.setup_compradores()
        self.setup_barcos()

    def setup_compradores(self):
        parent = self.compradores_frame
        btn_frame = ttk.Frame(parent)
        btn_frame.pack(fill=tk.X, pady=5)
        ttk.Button(btn_frame, text='+ Nuevo Pago', command=self.create_pago_comprador).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='🗑️ Eliminar', command=self.delete_pago_comprador).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='🔄 Refrescar', command=self.load_pagos_compradores).pack(side=tk.LEFT, padx=2)

        columns = ['id', 'Comprador', 'Factura', 'Monto', 'Fecha Pago']
        frame, self.tree_comp = self.setup_treeview(parent, columns, [50, 200, 120, 120, 120])
        self.load_pagos_compradores()

    def setup_barcos(self):
        parent = self.barcos_frame
        btn_frame = ttk.Frame(parent)
        btn_frame.pack(fill=tk.X, pady=5)
        ttk.Button(btn_frame, text='+ Nuevo Pago', command=self.create_pago_barco).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='🗑️ Eliminar', command=self.delete_pago_barco).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='🔄 Refrescar', command=self.load_pagos_barcos).pack(side=tk.LEFT, padx=2)

        columns = ['id', 'Barco', 'Lote', 'Monto', 'Fecha Pago']
        frame, self.tree_bar = self.setup_treeview(parent, columns, [50, 200, 120, 120, 120])
        self.load_pagos_barcos()

    def load_pagos_compradores(self):
        try:
            data = self.db.execute_query('''
                SELECT pc.*, c.nombre AS comprador_nombre, f.nro_factura
                FROM pagos_compradores pc
                LEFT JOIN compradores c ON pc.id_comprador = c.id
                LEFT JOIN facturas f ON pc.id_factura = f.id
                ORDER BY pc.id
            ''')
            for row in self.tree_comp.get_children():
                self.tree_comp.delete(row)
            for r in data:
                self.tree_comp.insert('', tk.END, values=[
                    r['id'], r['comprador_nombre'], r['nro_factura'],
                    r['monto'], r['fecha_pago']
                ])
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def load_pagos_barcos(self):
        try:
            data = self.db.execute_query('''
                SELECT pb.*, b.nombre AS barco_nombre, l.cod_lote
                FROM pagos_barcos pb
                LEFT JOIN barcos b ON pb.id_barco = b.id
                LEFT JOIN lotes l ON pb.id_lote = l.id
                ORDER BY pb.id
            ''')
            for row in self.tree_bar.get_children():
                self.tree_bar.delete(row)
            for r in data:
                self.tree_bar.insert('', tk.END, values=[
                    r['id'], r['barco_nombre'], r['cod_lote'],
                    r['monto'], r['fecha_pago']
                ])
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def get_compradores(self):
        return self.db.execute_query("SELECT id, CONCAT(codigo, ' - ', nombre) AS label FROM compradores ORDER BY nombre")

    def get_barcos(self):
        return self.db.execute_query("SELECT id, CONCAT(matricula, ' - ', nombre) AS label FROM barcos ORDER BY nombre")

    def get_facturas(self):
        return self.db.execute_query('SELECT id, nro_factura AS label FROM facturas ORDER BY nro_factura')

    def get_lotes(self):
        return self.db.execute_query('SELECT id, cod_lote AS label FROM lotes ORDER BY cod_lote')

    def create_pago_comprador(self):
        compradores = self.get_compradores()
        facturas = self.get_facturas()
        self._comp_data = compradores
        self._fact_data = facturas
        fields = {
            'id_comprador': {'label': 'Comprador', 'type': 'select', 'options': [c['label'] for c in compradores]},
            'id_factura': {'label': 'Factura', 'type': 'select', 'options': [f['label'] for f in facturas]},
            'monto': {'label': 'Monto'},
            'fecha_pago': {'label': 'Fecha Pago', 'type': 'date'},
        }
        dialog, entries = self.show_form_dialog(self.parent, 'Nuevo Pago de Comprador', fields, width=500)
        ttk.Button(dialog, text='Guardar',
                   command=lambda: self._save_pago_comp(dialog, entries)).pack(pady=10)

    def _save_pago_comp(self, dialog, entries):
        values = self.get_field_values(entries)
        if not all(values.values()):
            messagebox.showwarning('Campos requeridos', 'Todos los campos son obligatorios')
            return
        try:
            cmp_id = self._comp_data[[c['label'] for c in self._comp_data].index(values['id_comprador'])]['id']
            fac_id = self._fact_data[[f['label'] for f in self._fact_data].index(values['id_factura'])]['id']
            self.db.execute_query(
                'INSERT INTO pagos_compradores (id_comprador, id_factura, monto, fecha_pago) VALUES (?,?,?,?)',
                (cmp_id, fac_id, values['monto'], values['fecha_pago']),
                fetch=False
            )
            dialog.destroy()
            self.load_pagos_compradores()
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def create_pago_barco(self):
        barcos = self.get_barcos()
        lotes = self.get_lotes()
        self._bar_data = barcos
        self._lote_data = lotes
        fields = {
            'id_barco': {'label': 'Barco', 'type': 'select', 'options': [b['label'] for b in barcos]},
            'id_lote': {'label': 'Lote', 'type': 'select', 'options': [l['label'] for l in lotes]},
            'monto': {'label': 'Monto'},
            'fecha_pago': {'label': 'Fecha Pago', 'type': 'date'},
        }
        dialog, entries = self.show_form_dialog(self.parent, 'Nuevo Pago a Barco', fields, width=500)
        ttk.Button(dialog, text='Guardar',
                   command=lambda: self._save_pago_bar(dialog, entries)).pack(pady=10)

    def _save_pago_bar(self, dialog, entries):
        values = self.get_field_values(entries)
        if not all(values.values()):
            messagebox.showwarning('Campos requeridos', 'Todos los campos son obligatorios')
            return
        try:
            bar_id = self._bar_data[[b['label'] for b in self._bar_data].index(values['id_barco'])]['id']
            lot_id = self._lote_data[[l['label'] for l in self._lote_data].index(values['id_lote'])]['id']
            self.db.execute_query(
                'INSERT INTO pagos_barcos (id_barco, id_lote, monto, fecha_pago) VALUES (?,?,?,?)',
                (bar_id, lot_id, values['monto'], values['fecha_pago']),
                fetch=False
            )
            dialog.destroy()
            self.load_pagos_barcos()
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def delete_pago_comprador(self):
        selected = self.get_selected_id(self.tree_comp, 'id')
        if not selected:
            return
        if messagebox.askyesno('Confirmar', '¿Eliminar este pago?'):
            try:
                self.db.execute_query('DELETE FROM pagos_compradores WHERE id = ?', (selected,), fetch=False)
                self.load_pagos_compradores()
            except Exception as e:
                messagebox.showerror('Error', str(e))

    def delete_pago_barco(self):
        selected = self.get_selected_id(self.tree_bar, 'id')
        if not selected:
            return
        if messagebox.askyesno('Confirmar', '¿Eliminar este pago?'):
            try:
                self.db.execute_query('DELETE FROM pagos_barcos WHERE id = ?', (selected,), fetch=False)
                self.load_pagos_barcos()
            except Exception as e:
                messagebox.showerror('Error', str(e))
