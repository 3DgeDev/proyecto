import tkinter as tk
from tkinter import ttk, messagebox
from gui.mixins import TableViewMixin


class AuditoriaPanel(TableViewMixin):
    def __init__(self, parent, db):
        self.db = db
        self.parent = parent
        self.notebook = ttk.Notebook(parent)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.setup_auditoria_lotes()
        self.setup_auditoria_pujas()
        self.setup_auditoria_facturas()

    def setup_auditoria_lotes(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text='Auditoría Lotes')
        header = ttk.Label(frame, text='Auditoría de Lotes', style='Title.TLabel')
        header.pack(pady=5)
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(fill=tk.X, padx=10)
        ttk.Button(btn_frame, text='🔄 Refrescar',
                   command=lambda: self._load_auditoria('auditoria_lotes', self.tree_lotes)).pack(side=tk.LEFT, padx=2)

        columns = ['id', 'id_lote', 'operacion', 'datos_anteriores', 'datos_nuevos', 'created_at']
        display_cols = ['ID', 'ID Lote', 'Operación', 'Datos Anteriores', 'Datos Nuevos', 'Fecha']
        f, self.tree_lotes = self.setup_readonly_table(frame, display_cols,
                                                       [50, 70, 100, 250, 250, 180])
        self._load_auditoria('auditoria_lotes', self.tree_lotes)

    def setup_auditoria_pujas(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text='Auditoría Pujas')
        header = ttk.Label(frame, text='Auditoría de Pujas', style='Title.TLabel')
        header.pack(pady=5)
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(fill=tk.X, padx=10)
        ttk.Button(btn_frame, text='🔄 Refrescar',
                   command=lambda: self._load_auditoria('auditoria_pujas', self.tree_pujas)).pack(side=tk.LEFT, padx=2)

        columns = ['id', 'id_puja', 'operacion', 'datos_anteriores', 'datos_nuevos', 'created_at']
        display_cols = ['ID', 'ID Puja', 'Operación', 'Datos Anteriores', 'Datos Nuevos', 'Fecha']
        f, self.tree_pujas = self.setup_readonly_table(frame, display_cols,
                                                       [50, 70, 100, 250, 250, 180])
        self._load_auditoria('auditoria_pujas', self.tree_pujas)

    def setup_auditoria_facturas(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text='Auditoría Facturas')
        header = ttk.Label(frame, text='Auditoría de Facturas', style='Title.TLabel')
        header.pack(pady=5)
        btn_frame = ttk.Frame(frame)
        btn_frame.pack(fill=tk.X, padx=10)
        ttk.Button(btn_frame, text='🔄 Refrescar',
                   command=lambda: self._load_auditoria('auditoria_facturas', self.tree_facturas)).pack(side=tk.LEFT, padx=2)

        columns = ['id', 'id_factura', 'operacion', 'datos_anteriores', 'datos_nuevos', 'created_at']
        display_cols = ['ID', 'ID Factura', 'Operación', 'Datos Anteriores', 'Datos Nuevos', 'Fecha']
        f, self.tree_facturas = self.setup_readonly_table(frame, display_cols,
                                                          [50, 80, 100, 250, 250, 180])
        self._load_auditoria('auditoria_facturas', self.tree_facturas)

    def _load_auditoria(self, table_name, tree):
        id_col = {'auditoria_lotes': 'id_lote', 'auditoria_pujas': 'id_puja', 'auditoria_facturas': 'id_factura'}.get(table_name, 'id')
        try:
            data = self.db.execute_query(f'SELECT * FROM {table_name} ORDER BY id DESC')
            for row in tree.get_children():
                tree.delete(row)
            for r in data:
                ant = str(r.get('datos_anteriores', ''))[:80] if r.get('datos_anteriores') else '-'
                new = str(r.get('datos_nuevos', ''))[:80] if r.get('datos_nuevos') else '-'
                tree.insert('', tk.END, values=[
                    r.get('id', ''), r.get(id_col, ''),
                    r.get('operacion', ''), ant, new,
                    r.get('created_at', '')
                ])
        except Exception as e:
            messagebox.showerror('Error', f'Error al cargar {table_name}: {e}')
