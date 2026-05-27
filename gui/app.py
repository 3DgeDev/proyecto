import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from gui.panels.dashboard import DashboardPanel
from gui.panels.especies import EspeciesPanel
from gui.panels.barcos import BarcosPanel
from gui.panels.caladeros import CaladerosPanel
from gui.panels.compradores import CompradoresPanel
from gui.panels.lotes import LotesPanel
from gui.panels.faenas import FaenasPanel
from gui.panels.pujas import PujasPanel
from gui.panels.facturas import FacturasPanel
from gui.panels.pagos import PagosPanel
from gui.panels.vistas import VistasPanel
from gui.panels.comisiones import ComisionesPanel
from gui.panels.auditoria import AuditoriaPanel


class App:
    def __init__(self, root):
        self.root = root
        self.root.title('Lonja de Pescado - Sistema de Gestión')
        self.root.geometry('1200x700')
        self.root.minsize(1000, 600)

        self.db = Database()

        if not self.db.test_connection():
            messagebox.showerror(
                'Error de conexión',
                'No se pudo conectar a SQL Server.\n'
                'Verifique que el servidor esté corriendo y las credenciales en config.py'
            )

        self.panels = {}
        self.current_panel = None
        self.current_frame = None

        self.setup_styles()
        self.setup_ui()

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Menu.TButton', font=('Segoe UI', 10), padding=10, anchor='w')
        style.configure('MenuActive.TButton', font=('Segoe UI', 10, 'bold'), padding=10, anchor='w')
        style.configure('Title.TLabel', font=('Segoe UI', 16, 'bold'))
        style.configure('Card.TFrame', relief='solid', borderwidth=1)
        style.configure('DashboardCard.TLabel', font=('Segoe UI', 24, 'bold'), anchor='center')
        style.configure('DashboardText.TLabel', font=('Segoe UI', 9), anchor='center')

    def setup_ui(self):
        main_paned = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        main_paned.pack(fill=tk.BOTH, expand=True)

        menu_frame = ttk.Frame(main_paned, width=220)
        main_paned.add(menu_frame, weight=0)

        content_frame = ttk.Frame(main_paned)
        main_paned.add(content_frame, weight=1)

        self.content_frame = content_frame

        ttk.Label(menu_frame, text='LONJA DE PESCADO', font=('Segoe UI', 11, 'bold'),
                  background='#2c3e50', foreground='white', anchor='center').pack(fill=tk.X, pady=(0, 10))

        menu_items = [
            ('  Inicio', 'dashboard'),
            ('', None),
            ('DATOS MAESTROS', None),
            ('  Especies', 'especies'),
            ('  Barcos', 'barcos'),
            ('  Caladeros', 'caladeros'),
            ('  Compradores', 'compradores'),
            ('', None),
            ('OPERACIONES', None),
            ('  Lotes', 'lotes'),
            ('  Faenas', 'faenas'),
            ('  Pujas', 'pujas'),
            ('  Facturas', 'facturas'),
            ('  Pagos', 'pagos'),
            ('', None),
            ('CONSULTAS', None),
            ('  Vistas', 'vistas'),
            ('  Comisiones', 'comisiones'),
            ('  Auditoría', 'auditoria'),
        ]

        canvas = tk.Canvas(menu_frame, highlightthickness=0, width=220)
        scrollbar = ttk.Scrollbar(menu_frame, orient='vertical', command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind('<Configure>', lambda e: canvas.configure(scrollregion=canvas.bbox('all')))
        canvas.create_window((0, 0), window=scrollable_frame, anchor='nw')
        canvas.configure(yscrollcommand=scrollbar.set)

        for item, key in menu_items:
            if item == '':
                ttk.Separator(scrollable_frame, orient='horizontal').pack(fill=tk.X, pady=5)
            elif key is None:
                ttk.Label(scrollable_frame, text=item, font=('Segoe UI', 9, 'bold'),
                          foreground='#7f8c8d').pack(anchor='w', padx=10, pady=(10, 2))
            else:
                btn = ttk.Button(scrollable_frame, text=item, style='Menu.TButton',
                                 command=lambda k=key: self.show_panel(k))
                btn.pack(fill=tk.X, padx=5, pady=1)

        canvas.pack(side='left', fill=tk.BOTH, expand=True)
        scrollbar.pack(side='right', fill='y')

        self.show_panel('dashboard')

    def show_panel(self, key):
        if self.current_frame:
            self.current_frame.destroy()

        panel_class = {
            'dashboard': DashboardPanel,
            'especies': EspeciesPanel,
            'barcos': BarcosPanel,
            'caladeros': CaladerosPanel,
            'compradores': CompradoresPanel,
            'lotes': LotesPanel,
            'faenas': FaenasPanel,
            'pujas': PujasPanel,
            'facturas': FacturasPanel,
            'pagos': PagosPanel,
            'vistas': VistasPanel,
            'comisiones': ComisionesPanel,
            'auditoria': AuditoriaPanel,
        }.get(key)

        if panel_class:
            frame = ttk.Frame(self.content_frame)
            frame.pack(fill=tk.BOTH, expand=True)
            panel_class(frame, self.db)
            self.current_frame = frame
