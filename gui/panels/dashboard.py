import tkinter as tk
from tkinter import ttk


class DashboardPanel:
    def __init__(self, parent, db):
        self.db = db
        self.parent = parent

        header = ttk.Label(parent, text='Panel de Control', style='Title.TLabel')
        header.pack(pady=20)

        cards_frame = ttk.Frame(parent)
        cards_frame.pack(pady=20)

        queries = [
            ('Especies', 'SELECT COUNT(*) AS total FROM especies'),
            ('Barcos', 'SELECT COUNT(*) AS total FROM barcos'),
            ('Compradores', 'SELECT COUNT(*) AS total FROM compradores'),
            ('Lotes', 'SELECT COUNT(*) AS total FROM lotes'),
            ('Faenas', 'SELECT COUNT(*) AS total FROM faenas'),
            ('Facturas Pendientes', "SELECT COUNT(*) AS total FROM facturas WHERE estado = 'pendiente'"),
            ('Pujas Adjudicadas', 'SELECT COUNT(*) AS total FROM pujas WHERE adjudicado = 1'),
            ('Caladeros', 'SELECT COUNT(*) AS total FROM caladeros'),
        ]

        row = 0
        col = 0
        for title, query in queries:
            card = ttk.Frame(cards_frame, style='Card.TFrame', padding=15, width=200, height=100)
            card.grid(row=row, column=col, padx=10, pady=10)
            card.pack_propagate(False)

            try:
                result = self.db.execute_query(query)
                total = result[0]['total'] if result else 0
            except:
                total = '?'

            ttk.Label(card, text=str(total), style='DashboardCard.TLabel').pack(expand=True)
            ttk.Label(card, text=title, style='DashboardText.TLabel').pack()

            col += 1
            if col > 3:
                col = 0
                row += 1
