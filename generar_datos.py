import random
from datetime import datetime, timedelta

random.seed(42)

ESPECIE_COUNT = 55
BARCO_COUNT = 55
CALADERO_COUNT = 50
COMPRADOR_COUNT = 55
FAENA_COUNT = 60
LOTE_COUNT = 55
PUJA_COUNT = 60
FACTURA_COUNT = 55
FACTURA_LOTE_COUNT = 60
PAGO_BARCO_COUNT = 55
PAGO_COMPRADOR_COUNT = 55

ESPECIES = [
    ('MER-001', 'Merluza', 'Pescado blanco'),
    ('PUL-001', 'Pulpo', 'Molusco'),
    ('GAM-001', 'Gamba blanca', 'Marisco'),
    ('LEN-001', 'Lenguado', 'Pescado blanco'),
    ('BES-001', 'Besugo', 'Pescado blanco'),
    ('DOR-001', 'Dorada', 'Pescado blanco'),
    ('LUB-001', 'Lubina', 'Pescado blanco'),
    ('BAC-001', 'Bacalao', 'Pescado blanco'),
    ('BOQ-001', 'Boquerón', 'Pescado azul'),
    ('SAR-001', 'Sardina', 'Pescado azul'),
    ('ATO-001', 'Atún rojo', 'Pescado azul'),
    ('BON-001', 'Bonito', 'Pescado azul'),
    ('CAB-001', 'Caballa', 'Pescado azul'),
    ('ROD-001', 'Rodaballo', 'Pescado blanco'),
    ('RAP-001', 'Rape', 'Pescado blanco'),
    ('GAL-001', 'Gallo', 'Pescado blanco'),
    ('URT-001', 'Urta', 'Pescado blanco'),
    ('SAL-001', 'Salmonete', 'Pescado blanco'),
    ('CON-001', 'Congrio', 'Pescado blanco'),
    ('MER-002', 'Merluza sureña', 'Pescado blanco'),
    ('ALI-001', 'Almeja fina', 'Marisco'),
    ('MEJ-001', 'Mejillón', 'Marisco'),
    ('VIE-001', 'Vieira', 'Marisco'),
    ('NAV-001', 'Navaja', 'Marisco'),
    ('ZAN-001', 'Zamburiña', 'Marisco'),
    ('CIG-001', 'Cigala', 'Marisco'),
    ('LAN-001', 'Langostino', 'Marisco'),
    ('NEC-001', 'Nécora', 'Marisco'),
    ('BOG-001', 'Boga', 'Pescado blanco'),
    ('BRE-001', 'Breca', 'Pescado blanco'),
    ('SER-001', 'Serrano', 'Pescado blanco'),
    ('PAL-001', 'Palometa', 'Pescado azul'),
    ('JUR-001', 'Jurel', 'Pescado azul'),
    ('MEL-001', 'Melva', 'Pescado azul'),
    ('LIS-001', 'Lista', 'Pescado azul'),
    ('CHU-001', 'Chucla', 'Pescado azul'),
    ('ABD-001', 'Abadejo', 'Pescado blanco'),
    ('FAN-001', 'Faneca', 'Pescado blanco'),
    ('MAR-001', 'Marlo', 'Pescado blanco'),
    ('PER-001', 'Perca', 'Pescado blanco'),
    ('TRU-001', 'Trucha marina', 'Pescado blanco'),
    ('COR-001', 'Corvina', 'Pescado blanco'),
    ('PAI-001', 'Paila', 'Pescado blanco'),
    ('SAV-001', 'Sável', 'Pescado azul'),
    ('ANG-001', 'Anguila', 'Pescado blanco'),
    ('MTE-001', 'Mante', 'Molusco'),
    ('PUL-002', 'Pulpo pequeño', 'Molusco'),
    ('CAL-001', 'Calamar', 'Molusco'),
    ('SEP-001', 'Sepia', 'Molusco'),
    ('JIB-001', 'Jibia', 'Molusco'),
    ('PUL-003', 'Pota', 'Molusco'),
    ('CHI-001', 'Chirla', 'Marisco'),
    ('COQ-001', 'Coquina', 'Marisco'),
    ('BER-001', 'Berberecho', 'Marisco'),
    ('OSC-001', 'Ostra', 'Marisco'),
]

PUERTOS = ['Vigo', 'A Coruña', 'Bilbao', 'Santander', 'Gijón', 'Avilés', 'Burela', 'Celeiro', 'Ribeira', 'Portonovo', 'Marín', 'Baiona', 'Cangas', 'Moaña', 'Redondela', 'Sada', 'Ferrol', 'Cariño', 'Camariñas', 'Muxía', 'Fisterra', 'Muros', 'Noia', 'Portosín', 'Rianxo', 'Boiro', 'O Grove', 'Sanxenxo', 'Aldán', 'Bueu']

MUNICIPIOS_ESPANYA = ['Madrid', 'Barcelona', 'Valencia', 'Sevilla', 'Bilbao', 'Málaga', 'Zaragoza', 'Murcia', 'Palma', 'Las Palmas', 'A Coruña', 'Vigo', 'Gijón', 'Granada', 'Alicante', 'Córdoba', 'Salamanca', 'Toledo', 'Santander', 'Pamplona', 'León', 'Huelva', 'Cádiz', 'Almería', 'Badajoz', 'Logroño', 'Lugo', 'Ourense', 'Pontevedra', 'Santiago', 'Burgos', 'Valladolid', 'Zamora', 'Ávila', 'Segovia', 'Soria', 'Teruel', 'Cuenca', 'Ciudad Real', 'Albacete', 'Jaén', 'Huesca', 'Lleida', 'Girona', 'Tarragona', 'Castellón', 'Albacete', 'Guadalajara', 'Cáceres', 'Melilla', 'Ceuta']

def random_date(start, end):
    return start + timedelta(days=random.randint(0, (end - start).days))

pickn = lambda arr, n, unique=True: random.sample(arr, min(n, len(arr))) if unique else [random.choice(arr) for _ in range(n)]

letras = ['VI', 'CO', 'BA', 'BI', 'FE', 'MA', 'GI', 'AV', 'SA', 'ON', 'PO', 'CA', 'CU', 'MU', 'RI']
apellidos = ['García', 'Rodríguez', 'Martínez', 'López', 'González', 'Fernández', 'Pérez', 'Sánchez', 'Ramírez', 'Torres', 'Díaz', 'Moreno', 'Jiménez', 'Ruiz', 'Navarro', 'Serrano', 'Molina', 'Vega', 'Cruz', 'Reyes']
razones = ['Pescadería', 'Marisquería', 'Distribuidora', 'Mercado', 'Fresco', 'Congelados', 'Del Mar', 'Gourmet', 'Selecto', 'Popular', 'Central', 'Tradición', 'Galicia', 'Costa', 'Puerto', 'Noroeste', 'Mediterráneo', 'Canasta', 'Plaza', 'Rincón']
nombres_barco_prefix = ["Nuevo", "Virgen", "San", "Santa", "Estrella", "Mar", "Peña", "Ría", "Punta", "Cabo", "Monte", "Isla", "Puerto", "Playa"]
nombres_barco_suffix = ["María", "José", "Ana", "Manuel", "Pedro", "Carmen", "Antonio", "Francisco", "Isabel", "Dolores", "Rosa", "Miguel", "Jorge", "Lucía", "Elena", "Sofía", "Carlos", "Javier", "Pablo", "Andrés", "David", "Mario", "Raúl", "Alberto", "Luis", "Raquel", "Laura", "Cristina", "Marta", "Eva"]
nombres_cap = ["Juan", "Antonio", "Manuel", "Francisco", "José", "Luis", "Carlos", "Jorge", "Pedro", "Miguel", "Andrés", "David", "Javier", "Pablo", "Alberto", "Mario", "Raúl", "Sergio", "Alejandro", "Rafael", "Diego", "Ángel", "Daniel", "Vicente"]
clases_barco = ['arrastre', 'cerco', 'palangre', 'artesanal', 'nasas']
caladeros_adjectives = ["Norte","Sur","Este","Oeste","Central","Mayor","Menor","Grande","Chico","Profundo","Lejano","Cercano","Alto","Bajo","Nuevo","Viejo","Bravo","Tranquilo","Abierto","Cerrado","Rojo","Azul","Verde","Blanco","Negro","Dorado","Plateado","Marino","Costero","Oceánico","Interior","Exterior","Septentrional","Meridional","Oriental","Occidental","Austral","Boreal","Ártico","Antártico","Báltico","Nórdico","Sureño","Norteño","Suroriental","Suroccidental","Nororiental","Noroccidental","Inusual","Periférico"]
zonas_caladero = ['Cantábrico', 'Atlántico Norte', 'Atlántico Sur', 'Mediterráneo', 'Golfo de Cádiz', 'Mar de Alborán', 'Gran Sol', 'Banco Canario', 'Costas Gallegas', 'Rías Baixas', 'Rías Altas', 'Plataforma Continental', 'Golfo de Vizcaya', 'Estrecho de Gibraltar', 'Mar de las Antillas']
calles = ["Mayor", "Real", "Constitución", "Sol", "Puerto", "Mar", "Pesca", "Lonja", "Muelle", "Rúa", "Avenida", "Plaza", "Costa", "Marina", "Dársena", "Mercado", "Abastos", "Puerta"]

print('USE Lonja;')
print('GO')
print()


especies_data = []
for i in range(ESPECIE_COUNT):
    cod, nom, tip = ESPECIES[i]
    especies_data.append((cod, nom, tip))


barcos_data = []
for i in range(1, BARCO_COUNT + 1):
    l1 = random.choice(letras)
    l2 = random.choice(letras)
    while l2 == l1:
        l2 = random.choice(letras)
    mat = f'{l1}-{l2}-{random.randint(100, 9999)}'
    nom = f'{random.choice(nombres_barco_prefix)} {random.choice(nombres_barco_suffix)} {i}'
    cap = f'{random.choice(apellidos)}, {random.choice(nombres_cap)}'
    arm = f'{random.choice(apellidos)} {random.choice(apellidos)}'
    cls = random.choice(clases_barco)
    barcos_data.append((mat, nom, cls, cap, arm))


caladeros_data = []
for i in range(CALADERO_COUNT):
    nom = f'Caladero {caladeros_adjectives[i]}'
    ext = round(random.uniform(10, 500), 2)
    ubi = f'{random.choice(zonas_caladero)} (lat {random.uniform(36, 44):.2f}, lon {random.uniform(-10, 3):.2f})'
    caladeros_data.append((nom, ext, ubi))


compradores_data = []
comprador_tipos = []
for i in range(1, COMPRADOR_COUNT + 1):
    cod = f'COM-{i:03d}'
    nom = f'{random.choice(razones)} {random.choice(["del Puerto", "Marina", "del Mar", "Norte", "Sur", "Central", "Gallega", "de la Lonja", "del Cantábrico", "Costera", "de Confianza", "de Abastos", "Selecta", "de la Ría"])} {i}'
    ciudad = random.choice(MUNICIPIOS_ESPANYA)
    dirr = f'C/{random.choice(calles)}, {random.randint(1,50)}'
    cif = f'B{random.randint(10000000, 99999999)}'
    cuota = round(random.uniform(500, 5000), 2)
    tipo = 'credito' if i <= COMPRADOR_COUNT // 3 else 'contado'
    compradores_data.append((cod, nom, dirr, cif, cuota, tipo))
    comprador_tipos.append(tipo)

credito_ids = [i+1 for i, t in enumerate(comprador_tipos) if t == 'credito']

faenas_data = []
for _ in range(FAENA_COUNT):
    idb = random.randint(1, BARCO_COUNT)
    idc = random.randint(1, CALADERO_COUNT)
    ide = random.randint(1, ESPECIE_COUNT)
    kl = round(random.uniform(50, 5000), 2)
    fi = random_date(datetime(2025, 1, 1), datetime(2026, 5, 25))
    ff = fi + timedelta(days=random.randint(1, 7))
    faenas_data.append((idb, idc, ide, kl, fi, ff))

lotes_data = []
for i in range(1, LOTE_COUNT + 1):
    cod = f'LOTE-{i:04d}'
    ide = random.randint(1, ESPECIE_COUNT)
    idb = random.randint(1, BARCO_COUNT)
    cajas = random.randint(5, 100)
    kilos = round(cajas * random.uniform(5, 25), 2)
    fr = random_date(datetime(2025, 1, 1), datetime(2026, 5, 25))
    psk = round(random.uniform(3, 60), 2)
    pst = round(kilos * psk, 2)
    lotes_data.append((cod, ide, idb, cajas, kilos, fr, psk, pst))

pujas_data = []
for _ in range(PUJA_COUNT):
    idl = random.randint(1, LOTE_COUNT)
    idc = random.randint(1, COMPRADOR_COUNT)
    pck = round(random.uniform(3, 60), 2)
    pta = round(random.uniform(100, 5000), 2)
    adj = 1 if random.random() < 0.6 else 0
    pujas_data.append((idl, idc, pck, pta, adj))

facturas_data = []
for i in range(1, FACTURA_COUNT + 1):
    nf = f'FAC-{i:04d}'
    fe = random_date(datetime(2025, 1, 1), datetime(2026, 5, 25))
    imp = round(random.uniform(100, 10000), 2)
    te = random.choice(['comprador', 'barco'])
    ie = random.randint(1, COMPRADOR_COUNT) if te == 'comprador' else random.randint(1, BARCO_COUNT)
    cif = f'B{random.randint(10000000, 99999999)}'
    est = random.choice(['pendiente', 'pagado', None])
    facturas_data.append((nf, fe, imp, te, ie, cif, est))


facturas_lotes_set = set()
facturas_lotes_data = []
for _ in range(FACTURA_LOTE_COUNT):
    idf = random.randint(1, FACTURA_COUNT)
    idl = random.randint(1, LOTE_COUNT)
    while (idf, idl) in facturas_lotes_set:
        idf = random.randint(1, FACTURA_COUNT)
        idl = random.randint(1, LOTE_COUNT)
    facturas_lotes_set.add((idf, idl))
    facturas_lotes_data.append((idf, idl))


pagos_barcos_data = []
for _ in range(PAGO_BARCO_COUNT):
    idb = random.randint(1, BARCO_COUNT)
    idl = random.randint(1, LOTE_COUNT)
    m = round(random.uniform(200, 5000), 2)
    fp = random_date(datetime(2025, 1, 1), datetime(2026, 5, 25))
    pagos_barcos_data.append((idb, idl, m, fp))


pagos_compradores_data = []
for _ in range(PAGO_COMPRADOR_COUNT):
    idc = random.randint(1, COMPRADOR_COUNT)
    idf = random.randint(1, FACTURA_COUNT)
    m = round(random.uniform(100, 5000), 2)
    fp = random_date(datetime(2025, 1, 1), datetime(2026, 5, 25))
    pagos_compradores_data.append((idc, idf, m, fp))


def write_insert(table, cols, rows, use_identity=False):
    if use_identity:
        print(f'SET IDENTITY_INSERT {table} ON;')
    print(f'INSERT INTO {table} ({", ".join(cols)}) VALUES')
    lines = []
    for r in rows:
        fmt = []
        for v in r:
            if v is None:
                fmt.append('NULL')
            elif isinstance(v, int):
                fmt.append(str(v))
            elif isinstance(v, float):
                fmt.append(str(v))
            elif isinstance(v, datetime):
                fmt.append(f"'{v.strftime('%Y-%m-%d')}'")
            elif isinstance(v, str):
                fmt.append(f"'{v}'")
            else:
                fmt.append(str(v))
        lines.append(f'({", ".join(fmt)})')
    print(',\n'.join(lines) + ';')
    if use_identity:
        print(f'SET IDENTITY_INSERT {table} OFF;')
    print('GO')
    print()


print('-- 1. ESPECIES')
write_insert('especies', ['id', 'cod_especie', 'nombre', 'tipo', 'created_at', 'updated_at'],
             [(i+1, cod, nom, tip, '2025-01-01', None) for i, (cod, nom, tip) in enumerate(especies_data)],
             use_identity=True)


print('-- 2. BARCOS')
write_insert('barcos', ['id', 'matricula', 'nombre', 'clase', 'nombre_capitan', 'armador', 'created_at', 'updated_at'],
             [(i+1, mat, nom, cls, cap, arm, '2025-01-01', None) for i, (mat, nom, cls, cap, arm) in enumerate(barcos_data)],
             use_identity=True)


print('-- 3. CALADEROS')
write_insert('caladeros', ['id', 'nombre', 'extension', 'ubicacion', 'created_at', 'updated_at'],
             [(i+1, nom, ext, ubi, '2025-01-01', None) for i, (nom, ext, ubi) in enumerate(caladeros_data)],
             use_identity=True)


print('-- 4. COMPRADORES')
write_insert('compradores', ['id', 'codigo', 'nombre', 'direccion', 'cif', 'cuota_anual', 'tipo', 'created_at', 'updated_at'],
             [(i+1, cod, nom, dirr, cif, cuota, tipo, '2025-01-01', None) for i, (cod, nom, dirr, cif, cuota, tipo) in enumerate(compradores_data)],
             use_identity=True)


print('-- 5. COMPRADORES_CREDITO')
write_insert('compradores_credito', ['id', 'id_comprador', 'nro_cuenta_bancaria', 'importe_acumulado', 'fecha_vencimiento', 'created_at', 'updated_at'],
             [(i+1, idx, f'ES{random.randint(1000,9999)}{random.randint(1000,9999)}{random.randint(1000,9999)}{random.randint(1000,9999)}{random.randint(10,99)}',
               round(random.uniform(0, 10000), 2),
               random_date(datetime(2025, 1, 1), datetime(2026, 12, 31)).strftime('%Y-%m-%d'),
               '2025-01-01', None)
              for i, idx in enumerate(credito_ids)],
             use_identity=True)


print('-- 6. FAENAS')
write_insert('faenas', ['id', 'id_barco', 'id_caladero', 'id_especie', 'kilos', 'fecha_inicio', 'fecha_fin', 'created_at', 'updated_at'],
             [(i+1, idb, idc, ide, kl, fi, ff, '2025-01-01', None) for i, (idb, idc, ide, kl, fi, ff) in enumerate(faenas_data)],
             use_identity=True)


print('-- 7. LOTES')
write_insert('lotes', ['id', 'cod_lote', 'id_especie', 'id_barco', 'nro_cajas', 'kilos_totales', 'fecha_recepcion', 'precio_salida_kilo', 'precio_salida_total', 'created_at', 'updated_at'],
             [(i+1, cod, ide, idb, cajas, kilos, fr, psk, pst, '2025-01-01', None) for i, (cod, ide, idb, cajas, kilos, fr, psk, pst) in enumerate(lotes_data)],
             use_identity=True)

# ── 8. PUJAS ──
print('-- 8. PUJAS')
write_insert('pujas', ['id', 'id_lote', 'id_comprador', 'precio_compra_kilo', 'precio_total_adjudicacion', 'adjudicado', 'created_at', 'updated_at'],
             [(i+1, idl, idc, pck, pta, adj, '2025-01-01', None) for i, (idl, idc, pck, pta, adj) in enumerate(pujas_data)],
             use_identity=True)

# ── 9. FACTURAS ──
print('-- 9. FACTURAS')
write_insert('facturas', ['id', 'nro_factura', 'fecha_emision', 'importe_total', 'tipo_emisor', 'id_emisor', 'cif', 'estado', 'created_at', 'updated_at'],
             [(i+1, nf, fe, imp, te, ie, cif, est, '2025-01-01', None) for i, (nf, fe, imp, te, ie, cif, est) in enumerate(facturas_data)],
             use_identity=True)

# ── 10. FACTURAS_LOTES ──
print('-- 10. FACTURAS_LOTES')
write_insert('facturas_lotes', ['id', 'id_factura', 'id_lote', 'created_at', 'updated_at'],
             [(i+1, idf, idl, '2025-01-01', None) for i, (idf, idl) in enumerate(facturas_lotes_data)],
             use_identity=True)

# ── 11. PAGOS_BARCOS ──
print('-- 11. PAGOS_BARCOS')
write_insert('pagos_barcos', ['id', 'id_barco', 'id_lote', 'monto', 'fecha_pago', 'created_at', 'updated_at'],
             [(i+1, idb, idl, m, fp, '2025-01-01', None) for i, (idb, idl, m, fp) in enumerate(pagos_barcos_data)],
             use_identity=True)

# ── 12. PAGOS_COMPRADORES ──
print('-- 12. PAGOS_COMPRADORES')
write_insert('pagos_compradores', ['id', 'id_comprador', 'id_factura', 'monto', 'fecha_pago', 'created_at', 'updated_at'],
             [(i+1, idc, idf, m, fp, '2025-01-01', None) for i, (idc, idf, m, fp) in enumerate(pagos_compradores_data)],
             use_identity=True)
