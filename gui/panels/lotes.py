import tkinter as tk
from tkinter import ttk, messagebox
from gui.mixins import CrudMixin


class LotesPanel(CrudMixin):
    def __init__(self, parent, db):
        self.db = db
        self.parent = parent
        self.columns = ['id', 'cod_lote', 'id_especie', 'id_barco', 'nro_cajas',
                        'kilos_totales', 'fecha_recepcion', 'precio_salida_kilo', 'precio_salida_total']
        self.setup_ui()
        self.load_data()

    def setup_ui(self):
        header = ttk.Label(self.parent, text='Gestión de Lotes', style='Title.TLabel')
        header.pack(pady=10)
        btn_frame = ttk.Frame(self.parent)
        btn_frame.pack(fill=tk.X, padx=10)
        ttk.Button(btn_frame, text='+ Nuevo', command=self.create).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='✏️ Editar', command=self.edit).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='🗑️ Eliminar', command=self.delete).pack(side=tk.LEFT, padx=2)
        ttk.Button(btn_frame, text='🔄 Refrescar', command=self.load_data).pack(side=tk.LEFT, padx=2)
        frame, self.tree = self.setup_treeview(self.parent, self.columns,
                                                [50, 100, 80, 80, 80, 100, 120, 120, 120])
        self.tree.bind('<Double-1>', lambda e: self.edit())

    def load_data(self):
        try:
            data = self.db.execute_query('''
                SELECT l.*, e.nombre AS especie_nombre, b.nombre AS barco_nombre
                FROM lotes l
                LEFT JOIN especies e ON l.id_especie = e.id
                LEFT JOIN barcos b ON l.id_barco = b.id
                ORDER BY l.id
            ''')
            display_cols = ['id', 'cod_lote', 'especie_nombre', 'barco_nombre',
                            'nro_cajas', 'kilos_totales', 'fecha_recepcion',
                            'precio_salida_kilo', 'precio_salida_total']
            display_tree_columns = ['id', 'cod_lote', 'Especie', 'Barco', 'Cajas',
                                    'Kilos', 'Fecha Recepción', 'Precio Kilo', 'Precio Total']
            self.tree['columns'] = display_tree_columns
            for col in display_tree_columns:
                self.tree.heading(col, text=col)
            widths = [50, 100, 80, 80, 80, 100, 120, 120, 120]
            for i, col in enumerate(display_tree_columns):
                self.tree.column(col, width=widths[i], minwidth=80)
            for row in self.tree.get_children():
                self.tree.delete(row)
            for record in data:
                values = [record.get(c, '') for c in display_cols]
                self.tree.insert('', tk.END, values=values)
            self._data = data
        except Exception as e:
            messagebox.showerror('Error', str(e))

    def get_especies(self):
        return self.db.execute_query("SELECT id, CONCAT(cod_especie, ' - ', nombre) AS label FROM especies ORDER BY nombre")

    def get_barcos(self):
        return self.db.execute_query("SELECT id, CONCAT(matricula, ' - ', nombre) AS label FROM barcos ORDER BY nombre")

    def create(self):
        especies = self.get_especies()
        barcos = self.get_barcos()
        fields = {
            'cod_lote': {'label': 'Código Lote'},
            'id_especie': {'label': 'Especie', 'type': 'select',
                           'options': [e['label'] for e in especies]},
            'id_barco': {'label': 'Barco', 'type': 'select',
                         'options': [b['label'] for b in barcos]},
            'nro_cajas': {'label': 'N° Cajas'},
            'kilos_totales': {'label': 'Kilos Totales'},
            'fecha_recepcion': {'label': 'Fecha Recepción', 'type': 'date'},
            'precio_salida_kilo': {'label': 'Precio Salida Kilo'},
            'precio_salida_total': {'label': 'Precio Salida Total'},
        }
        dialog, entries = self.show_form_dialog(self.parent, 'Nuevo Lote', fields, width=550)
        self._especies_data = especies
        self._barcos_data = barcos
        ttk.Button(dialog, text='Guardar',
                   command=lambda: self.save_create(dialog, entries)).pack(pady=10)

    def save_create(self, dialog, entries):
        values = self.get_field_values(entries)
        required = ['cod_lote', 'id_especie', 'id_barco', 'nro_cajas', 'kilos_totales', 'fecha_recepcion']
        if not all(values.get(r) for r in required):
            messagebox.showwarning('Campos requeridos', 'Complete todos los campos obligatorios')
            return
        try:
            esp_id = self._especies_data[[e['label'] for e in self._especies_data].index(values['id_especie'])]['id']
            bar_id = self._barcos_data[[b['label'] for b in self._barcos_data].index(values['id_barco'])]['id']
            self.db.execute_query(
                '''INSERT INTO lotes (cod_lote, id_especie, id_barco, nro_cajas, kilos_totales,
                   fecha_recepcion, precio_salida_kilo, precio_salida_total)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
                (values['cod_lote'], esp_id, bar_id, values['nro_cajas'],
                 values['kilos_totales'], values['fecha_recepcion'],
                 values['precio_salida_kilo'], values['precio_salida_total']),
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
            data = self.db.execute_query('SELECT * FROM lotes WHERE id = ?', (selected,))
            if not data:
                return
            record = data[0]
        except Exception as e:
            messagebox.showerror('Error', str(e))
            return
        especies = self.get_especies()
        barcos = self.get_barcos()
        esp_label = [e['label'] for e in especies if e['id'] == record['id_especie']]
        bar_label = [b['label'] for b in barcos if b['id'] == record['id_barco']]
        record['id_especie'] = esp_label[0] if esp_label else ''
        record['id_barco'] = bar_label[0] if bar_label else ''
        fields = {
            'cod_lote': {'label': 'Código Lote'},
            'id_especie': {'label': 'Especie', 'type': 'select',
                           'options': [e['label'] for e in especies]},
            'id_barco': {'label': 'Barco', 'type': 'select',
                         'options': [b['label'] for b in barcos]},
            'nro_cajas': {'label': 'N° Cajas'},
            'kilos_totales': {'label': 'Kilos Totales'},
            'fecha_recepcion': {'label': 'Fecha Recepción', 'type': 'date'},
            'precio_salida_kilo': {'label': 'Precio Salida Kilo'},
            'precio_salida_total': {'label': 'Precio Salida Total'},
        }
        dialog, entries = self.show_form_dialog(self.parent, 'Editar Lote', fields, record, width=550)
        self._especies_data = especies
        self._barcos_data = barcos
        ttk.Button(dialog, text='Guardar',
                   command=lambda: self.save_edit(dialog, entries, selected)).pack(pady=10)

    def save_edit(self, dialog, entries, record_id):
        values = self.get_field_values(entries)
        if not all(values.get(r) for r in ['cod_lote', 'nro_cajas', 'kilos_totales']):
            messagebox.showwarning('Campos requeridos', 'Complete todos los campos obligatorios')
            return
        try:
            esp_id = self._especies_data[[e['label'] for e in self._especies_data].index(values['id_especie'])]['id']
            bar_id = self._barcos_data[[b['label'] for b in self._barcos_data].index(values['id_barco'])]['id']
            self.db.execute_query(
                '''UPDATE lotes SET cod_lote=?, id_especie=?, id_barco=?, nro_cajas=?,
                   kilos_totales=?, fecha_recepcion=?, precio_salida_kilo=?, precio_salida_total=?
                   WHERE id=?''',
                (values['cod_lote'], esp_id, bar_id, values['nro_cajas'],
                 values['kilos_totales'], values['fecha_recepcion'],
                 values['precio_salida_kilo'], values['precio_salida_total'], record_id),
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
        if messagebox.askyesno('Confirmar', '¿Eliminar este lote?'):
            try:
                self.db.execute_query('DELETE FROM lotes WHERE id = ?', (selected,), fetch=False)
                self.load_data()
            except Exception as e:
                messagebox.showerror('Error', str(e))
