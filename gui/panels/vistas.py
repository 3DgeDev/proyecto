import tkinter as tk
from tkinter import ttk, messagebox
from gui.mixins import TableViewMixin


class VistasPanel(TableViewMixin):
    def __init__(self, parent, db):
        self.db = db
        self.parent = parent
        self.notebook = ttk.Notebook(parent)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.setup_vista_lotes()
        self.setup_vista_facturacion()
        self.setup_vista_faenas()

    def setup_vista_lotes(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text='Lotes Subastados')

        header = ttk.Label(frame, text='Vista: Lotes Subastados', style='Title.TLabel')
        header.pack(pady=5)

        columns = ['cod_lote', 'especie', 'tipo_especie', 'barco', 'matricula',
                   'nombre_capitan', 'nro_cajas', 'kilos_totales', 'fecha_recepcion',
                   'precio_compra_kilo', 'precio_total_adjudicacion', 'comprador', 'cif']
        display_cols = ['Código', 'Especie', 'Tipo', 'Barco', 'Matrícula',
                        'Capitán', 'Cajas', 'Kilos', 'Fecha Recep.',
                        'Precio Kilo', 'Precio Total', 'Comprador', 'CIF']
        f, self.tree_lotes = self.setup_readonly_table(frame, display_cols,
                                                       [80, 120, 100, 120, 100, 120, 60, 80, 100, 100, 100, 150, 100])
        self._load_view('vista_lotes_subastados', self.tree_lotes, display_cols, columns)

    def setup_vista_facturacion(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text='Facturación Completa')

        header = ttk.Label(frame, text='Vista: Facturación Completa', style='Title.TLabel')
        header.pack(pady=5)

        columns = ['nro_factura', 'fecha_emision', 'importe_total', 'tipo_emisor',
                   'entidad', 'cif', 'cod_lote', 'kilos_totales', 'especie']
        display_cols = ['N° Factura', 'Fecha', 'Importe Total', 'Tipo',
                        'Entidad', 'CIF', 'Lote', 'Kilos', 'Especie']
        f, self.tree_fact = self.setup_readonly_table(frame, display_cols,
                                                      [100, 100, 120, 80, 200, 120, 100, 80, 150])
        self._load_view('vista_facturacion_completa', self.tree_fact, display_cols, columns)

    def setup_vista_faenas(self):
        frame = ttk.Frame(self.notebook)
        self.notebook.add(frame, text='Faenas por Barco')

        header = ttk.Label(frame, text='Vista: Faenas por Barco', style='Title.TLabel')
        header.pack(pady=5)

        columns = ['matricula', 'barco', 'especie', 'kilos', 'fecha_inicio', 'fecha_fin']
        display_cols = ['Matrícula', 'Barco', 'Especie', 'Kilos', 'Fecha Inicio', 'Fecha Fin']
        f, self.tree_fae = self.setup_readonly_table(frame, display_cols,
                                                     [120, 200, 150, 100, 120, 120])
        self._load_view('vista_faenas_por_barco', self.tree_fae, display_cols, columns)

    def _load_view(self, view_name, tree, display_cols, db_cols):
        try:
            data = self.db.execute_query(f'SELECT * FROM {view_name}')
            self.refresh_treeview(tree, display_cols, [
                {display_cols[i]: row.get(db_cols[i], '') for i in range(len(display_cols))}
                for row in data
            ])
        except Exception as e:
            messagebox.showerror('Error', f'No se pudo cargar la vista {view_name}: {e}')
