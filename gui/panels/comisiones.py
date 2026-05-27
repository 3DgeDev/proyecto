import tkinter as tk
from tkinter import ttk, messagebox
from gui.mixins import TableViewMixin


class ComisionesPanel(TableViewMixin):
    def __init__(self, parent, db):
        self.db = db
        self.parent = parent

        header = ttk.Label(parent, text='Cálculo de Comisiones (5% por factura)', style='Title.TLabel')
        header.pack(pady=10)

        btn_frame = ttk.Frame(parent)
        btn_frame.pack(fill=tk.X, padx=10, pady=5)
        ttk.Button(btn_frame, text='📊 Calcular Comisiones',
                   command=self.calcular).pack(side=tk.LEFT, padx=2)

        columns = ['N° Factura', 'Importe Total', 'Comisión (5%)']
        frame, self.tree = self.setup_readonly_table(parent, columns, [200, 200, 200])
        self.result_data = []

    def calcular(self):
        try:
            results = self.db.execute_procedure('sp_calculo_comisiones_lonja')
            for row in self.tree.get_children():
                self.tree.delete(row)
            for r in results:
                nro = r.get('nro_factura', '')
                total = r.get('importe_total', '')
                comision = r.get('comision', '')
                if total is None:
                    total = '-'
                    self.tree.insert('', tk.END, values=['─── TOTAL ───', '', comision],
                                     tags=('total',))
                else:
                    self.tree.insert('', tk.END, values=[nro, total, comision])
            self.tree.tag_configure('total', font=('Segoe UI', 10, 'bold'))
        except Exception as e:
            messagebox.showerror('Error', f'Error al ejecutar el procedimiento: {e}')
