import tkinter as tk
from tkinter import ttk, messagebox

class CrudMixin:
    def setup_treeview(self, parent, columns, col_widths=None):
        frame = ttk.Frame(parent)
        frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        tree_frame = ttk.Frame(frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)

        scroll_y = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL)
        scroll_x = ttk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)

        tree = ttk.Treeview(tree_frame, columns=columns, show='headings',
                            yscrollcommand=scroll_y.set, xscrollcommand=scroll_x.set)
        scroll_y.config(command=tree.yview)
        scroll_x.config(command=tree.xview)

        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        for i, col in enumerate(columns):
            tree.heading(col, text=col.replace('_', ' ').title())
            if col_widths and i < len(col_widths):
                tree.column(col, width=col_widths[i], minwidth=80)
            else:
                tree.column(col, width=120, minwidth=80)

        return frame, tree

    def refresh_treeview(self, tree, columns, data):
        for row in tree.get_children():
            tree.delete(row)
        for record in data:
            values = [record.get(col, '') for col in columns]
            tree.insert('', tk.END, values=values)

    def get_selected_id(self, tree, id_column='id'):
        selection = tree.selection()
        if not selection:
            messagebox.showwarning('Seleccionar registro', 'Por favor seleccione un registro')
            return None
        values = tree.item(selection[0], 'values')
        tree_columns = tree['columns']
        if id_column in tree_columns:
            idx = tree_columns.index(id_column)
            return values[idx]
        return values[0]

    def show_form_dialog(self, parent, title, fields, values=None, width=500):
        dialog = tk.Toplevel(parent)
        dialog.title(title)
        dialog.geometry(f'{width}x{400}')
        dialog.resizable(False, False)
        dialog.transient(parent)
        dialog.grab_set()

        frame = ttk.Frame(dialog, padding=20)
        frame.pack(fill=tk.BOTH, expand=True)

        entries = {}
        row = 0
        for field_name, field_config in fields.items():
            ttk.Label(frame, text=field_config.get('label', field_name)).grid(row=row, column=0, sticky='w', pady=5)
            if field_config.get('type') == 'select':
                var = tk.StringVar()
                combo = ttk.Combobox(frame, textvariable=var, values=field_config['options'], state='readonly', width=40)
                combo.grid(row=row, column=1, pady=5, padx=10)
                if values and field_name in values:
                    combo.set(str(values[field_name]) if values[field_name] is not None else '')
                entries[field_name] = var
            elif field_config.get('type') == 'date':
                var = tk.StringVar()
                entry = ttk.Entry(frame, textvariable=var, width=43)
                entry.grid(row=row, column=1, pady=5, padx=10)
                if values and field_name in values:
                    var.set(str(values[field_name]) if values[field_name] is not None else '')
                entries[field_name] = var
                ttk.Label(frame, text='(YYYY-MM-DD)', foreground='gray').grid(row=row, column=2, padx=5)
            elif field_config.get('type') == 'enum':
                var = tk.StringVar()
                combo = ttk.Combobox(frame, textvariable=var, values=field_config['options'], state='readonly', width=40)
                combo.grid(row=row, column=1, pady=5, padx=10)
                if values and field_name in values:
                    combo.set(str(values[field_name]) if values[field_name] is not None else '')
                entries[field_name] = var
            else:
                var = tk.StringVar()
                entry = ttk.Entry(frame, textvariable=var, width=43)
                entry.grid(row=row, column=1, pady=5, padx=10)
                if values and field_name in values:
                    var.set(str(values[field_name]) if values[field_name] is not None else '')
                entries[field_name] = var
            row += 1

        return dialog, entries

    def get_field_values(self, entries):
        return {k: v.get() for k, v in entries.items()}


class TableViewMixin(CrudMixin):
    def setup_readonly_table(self, parent, columns, col_widths=None):
        return self.setup_treeview(parent, columns, col_widths)

    def load_data(self, tree, columns, data):
        self.refresh_treeview(tree, columns, data)
