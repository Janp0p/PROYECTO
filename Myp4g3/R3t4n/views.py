"""
views.py — MotoVerse GTA
========================
Lógica de backend para el sitio de motos de GTA Online.
Cada función renderiza su template correspondiente con los datos del contexto.

ESTRUCTURA DE DATOS:
  • MARCAS_DATA  — Diccionario con info de cada fabricante ficticio
  • MOTOS_DATA   — Lista de todas las motos (sin modelos de base de datos por ahora,
                   listo para migrar a modelos Django cuando lo necesites)

BACKEND HOOKS (listos para conectar):
  • Las vistas devuelven contexto Python puro.
  • Para conectar a BD: reemplaza las funciones get_marca() / get_moto()
    por consultas de Django ORM (Marca.objects.get(...), etc.)
"""

from django.shortcuts import render, get_object_or_404


# ─────────────────────────────────────────────────────────────
#  DATOS ESTÁTICOS (reemplaza con modelos Django si lo deseas)
# ─────────────────────────────────────────────────────────────

MARCAS_DATA = {
    'western': {
        'slug':        'western',
        'nombre':      'Western Motorcycle Company',
        'emoji':       '🏍️',
        'categoria':   'Americana · Chopper / Supersport',
        'descripcion': (
            'Western es la marca más icónica de choppers en GTA Online. '
            'Fabrica desde choppers clásicos hasta motos de gran carácter como la '
            'Daemon, Nightblade, Zombie Chopper y Deathbike.'
        ),
    },
    'pegassi': {
        'slug':        'pegassi',
        'nombre':      'Pegassi',
        'emoji':       '🦅',
        'categoria':   'Italiana · Supersport / Sport',
        'descripcion': (
            'Pegassi encarna la elegancia italiana y la potencia extrema. '
            'El Bati 801RR es una de las motos sport más populares del servidor, '
            'y el Oppressor MK II redefinió el meta del juego.'
        ),
    },
    'nagasaki': {
        'slug':        'nagasaki',
        'nombre':      'Nagasaki',
        'emoji':       '🏍️',
        'categoria':   'Japonesa · Supersport / Dirt / Offroad',
        'descripcion': (
            'Nagasaki combina tecnología japonesa de vanguardia con diseños únicos. '
            'El Shotaro es su joya futurista, mientras el Blazer domina cualquier terreno.'
        ),
    },
    'maibatsu': {
        'slug':        'maibatsu',
        'nombre':      'Maibatsu',
        'emoji':       '🌸',
        'categoria':   'Japonesa · Dirt / Off-Road',
        'descripcion': (
            'Maibatsu es sinónimo de dirt bikes en GTA Online. '
            'La Sanchez es una de las motos más baratas y versátiles del juego, '
            'perfecta para los terrenos montañosos de Blaine County.'
        ),
    },
    'dinka': {
        'slug':        'dinka',
        'nombre':      'Dinka',
        'emoji':       '🔵',
        'categoria':   'Japonesa · Sport',
        'descripcion': (
            'Dinka produce motos sport de alto rendimiento inspiradas en marcas japonesas reales. '
            'La Vindicator y el Thrust son sus modelos más destacados.'
        ),
    },
    'lcc': {
        'slug':        'lcc',
        'nombre':      'LCC',
        'emoji':       '🏆',
        'categoria':   'Británica · Cruiser / Clásica',
        'descripcion': (
            'LCC (Liberty City Choppers) fabrica motos con carácter británico clásico. '
            'Perfectas para quienes buscan estilo por encima de velocidad pura.'
        ),
    },
    'shitzu': {
        'slug':        'shitzu',
        'nombre':      'Shitzu',
        'emoji':       '🌊',
        'categoria':   'Japonesa · Sport / Hover / Especial',
        'descripcion': (
            'Shitzu produce desde motos clásicas como la PCJ 600 hasta la dragster '
            'más rápida del juego, la legendaria Hakuchou Drag, además de la Hakuchou.'
        ),
    },
    'principe': {
        'slug':        'principe',
        'nombre':      'Principe',
        'emoji':       '👑',
        'categoria':   'Española · Sport / Naked',
        'descripcion': (
            'Principe fabrica motos sport y naked con influencia española. '
            'La Lectro es su modelo eléctrico más destacado.'
        ),
    },
}

MOTOS_DATA = {
    # ── SHITZU ──
    'hakuchou-drag': {
        'slug':          'hakuchou-drag',
        'nombre':        'Shitzu Hakuchou Drag',
        'marca':         'Shitzu',
        'marca_slug':    'shitzu',
        'emoji':         '⚡',
        'categoria':     'Supersport · Dragster',
        'clase':         'Moto',
        'descripcion': (
            'La Hakuchou Drag es la motocicleta más rápida de GTA Online. '
            'Diseñada específicamente para circuitos de drag racing, su aerodinámica extrema '
            'y su posición de conducción agresiva la hacen incomparable en rectas largas. '
            'Inspirada en la Kawasaki Ninja H2R y la Suzuki Hayabusa del mundo real. '
            'Si quieres ser el primero en cruzar la línea de meta, esta es tu moto.'
        ),
        'velocidad':     100,
        'aceleracion':   88,
        'manejo':        72,
        'frenado':       75,
        'velocidad_kmh': '214',
        'traccion':      'RWD',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Legendary Motorsport',
        'precio':        '976,000',
        'precio_descuento': True,
        'precio_normal': '976,000',
        'descuento':     20,
        'ranking':       1,
    },
    'bati-801rr': {
        'slug':          'bati-801rr',
        'nombre':        'Pegassi Bati 801RR',
        'marca':         'Pegassi',
        'marca_slug':    'pegassi',
        'emoji':         '🏍️',
        'categoria':     'Supersport',
        'clase':         'Moto',
        'descripcion': (
            'La Bati 801RR es la versión de carreras de la legendaria Bati 801. '
            'Más potente, más ágil y con una aerodinámica superior. '
            'Durante años fue la moto más rápida del juego. '
            'Inspirada en la Ducati 1199 Panigale R.'
        ),
        'velocidad':     95,
        'aceleracion':   90,
        'manejo':        85,
        'frenado':       80,
        'velocidad_kmh': '200',
        'traccion':      'RWD',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Southern San Andreas Super Autos',
        'precio':        '15,000',
        'precio_descuento': False,
        'precio_normal': '15,000',
        'descuento':     0,
        'ranking':       2,
    },
    'hakuchou': {
        'slug':          'hakuchou',
        'nombre':        'Shitzu Hakuchou',
        'marca':         'Shitzu',
        'marca_slug':    'shitzu',
        'emoji':         '⚡',
        'categoria':     'Supersport',
        'clase':         'Moto',
        'descripcion': (
            'La versión sport de la línea Hakuchou. Más manejable que la Drag, '
            'pero igualmente rápida en circuitos mixtos. '
            'Inspirada en la Suzuki Hayabusa.'
        ),
        'velocidad':     93,
        'aceleracion':   85,
        'manejo':        82,
        'frenado':       78,
        'velocidad_kmh': '196',
        'traccion':      'RWD',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Legendary Motorsport',
        'precio':        '82,000',
        'precio_descuento': False,
        'precio_normal': '82,000',
        'descuento':     0,
        'ranking':       3,
    },
    'shotaro': {
        'slug':          'shotaro',
        'nombre':        'Nagasaki Shotaro',
        'marca':         'Nagasaki',
        'marca_slug':    'nagasaki',
        'emoji':         '🌀',
        'categoria':     'Supersport · Futurista',
        'clase':         'Moto',
        'descripcion': (
            'Inspirada en la icónica moto de TRON, la Shotaro es una de las motos '
            'más llamativas de GTA Online. Su diseño futurista y su velocidad de '
            'primer nivel la convierten en una moto de colección obligatoria. '
            'Disponible en el Maze Bank Arena.'
        ),
        'velocidad':     92,
        'aceleracion':   88,
        'manejo':        78,
        'frenado':       76,
        'velocidad_kmh': '192',
        'traccion':      'RWD',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Maze Bank Arena',
        'precio':        '2,225,000',
        'precio_descuento': False,
        'precio_normal': '2,225,000',
        'descuento':     0,
        'ranking':       4,
    },
    'deathbike': {
        'slug':          'deathbike',
        'nombre':        'Western Deathbike (Future Shock)',
        'marca':         'Western Motorcycle Company',
        'marca_slug':    'western',
        'emoji':         '💀',
        'categoria':     'Arena War · Supersport',
        'clase':         'Moto',
        'descripcion': (
            'La versión Future Shock de la Deathbike es una bestia modificada para '
            'el Arena War. Con variantes que incluyen lanzallamas, sierra circular y '
            'más armamento, es tan letal como veloz. '
            'Solo disponible en el Maze Bank Arena.'
        ),
        'velocidad':     91,
        'aceleracion':   87,
        'manejo':        70,
        'frenado':       65,
        'velocidad_kmh': '188',
        'traccion':      'RWD',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Maze Bank Arena',
        'precio':        '1,269,000',
        'precio_descuento': False,
        'precio_normal': '1,269,000',
        'descuento':     0,
        'ranking':       5,
    },
    'bati-801': {
        'slug':          'bati-801',
        'nombre':        'Pegassi Bati 801',
        'marca':         'Pegassi',
        'marca_slug':    'pegassi',
        'emoji':         '🏍️',
        'categoria':     'Sport',
        'clase':         'Moto',
        'descripcion':   'La Bati 801 es una de las motos sport más populares del juego. Versátil, rápida y asequible.',
        'velocidad':     90,
        'aceleracion':   88,
        'manejo':        84,
        'frenado':       78,
        'velocidad_kmh': '186',
        'traccion':      'RWD',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Southern San Andreas Super Autos',
        'precio':        '15,000',
        'precio_descuento': False,
        'precio_normal': '15,000',
        'descuento':     0,
        'ranking':       6,
    },
    'vindicator': {
        'slug':          'vindicator',
        'nombre':        'Dinka Vindicator',
        'marca':         'Dinka',
        'marca_slug':    'dinka',
        'emoji':         '🔵',
        'categoria':     'Sport',
        'clase':         'Moto',
        'descripcion':   'La Vindicator de Dinka combina potencia y elegancia. Inspirada en las mejores superbikes japonesas.',
        'velocidad':     85,
        'aceleracion':   82,
        'manejo':        80,
        'frenado':       75,
        'velocidad_kmh': '175',
        'traccion':      'RWD',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Southern San Andreas Super Autos',
        'precio':        '22,000',
        'precio_descuento': False,
        'precio_normal': '22,000',
        'descuento':     0,
        'ranking':       12,
    },
    'double-t': {
        'slug':          'double-t',
        'nombre':        'LCC Double T Custom',
        'marca':         'LCC',
        'marca_slug':    'lcc',
        'emoji':         '🏍️',
        'categoria':     'Cruiser',
        'clase':         'Moto',
        'descripcion':   'Una cruiser clásica con toques modernos. Ideal para rodar por Los Santos con estilo.',
        'velocidad':     75,
        'aceleracion':   70,
        'manejo':        72,
        'frenado':       68,
        'velocidad_kmh': '160',
        'traccion':      'RWD',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Southern San Andreas Super Autos',
        'precio':        '16,000',
        'precio_descuento': False,
        'precio_normal': '16,000',
        'descuento':     0,
        'ranking':       22,
    },
    'vortex': {
        'slug':          'vortex',
        'nombre':        'Shitzu Vortex',
        'marca':         'Shitzu',
        'marca_slug':    'shitzu',
        'emoji':         '🌪️',
        'categoria':     'Especial · Hover',
        'clase':         'Moto',
        'descripcion':   'La Vortex es un vehículo de hovercaft capaz de flotar sobre el agua y el suelo. Única en su clase.',
        'velocidad':     72,
        'aceleracion':   65,
        'manejo':        55,
        'frenado':       50,
        'velocidad_kmh': '145',
        'traccion':      'Hover',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Warstock Cache & Carry',
        'precio':        '2,998,990',
        'precio_descuento': False,
        'precio_normal': '2,998,990',
        'descuento':     0,
        'ranking':       28,
    },
    'daemon': {
        'slug':          'daemon',
        'nombre':        'Western Daemon',
        'marca':         'Western Motorcycle Company',
        'marca_slug':    'western',
        'emoji':         '😈',
        'categoria':     'Chopper',
        'clase':         'Moto',
        'descripcion':   'El Daemon es el chopper por excelencia de GTA Online. Inspirado en las Harley-Davidson del mundo real.',
        'velocidad':     70,
        'aceleracion':   68,
        'manejo':        65,
        'frenado':       62,
        'velocidad_kmh': '150',
        'traccion':      'RWD',
        'asientos':      2,
        'personalizable': True,
        'disponible_en': 'Southern San Andreas Super Autos',
        'precio':        '82,000',
        'precio_descuento': False,
        'precio_normal': '82,000',
        'descuento':     0,
        'ranking':       25,
    },
    'zombie-chopper': {
        'slug':          'zombie-chopper',
        'nombre':        'Western Zombie Chopper',
        'marca':         'Western Motorcycle Company',
        'marca_slug':    'western',
        'emoji':         '🧟',
        'categoria':     'Chopper',
        'clase':         'Moto',
        'descripcion':   'El Zombie Chopper tiene un estilo custom post-apocalíptico único. Perfecto para el personaje outlaw.',
        'velocidad':     68,
        'aceleracion':   65,
        'manejo':        63,
        'frenado':       60,
        'velocidad_kmh': '145',
        'traccion':      'RWD',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Southern San Andreas Super Autos',
        'precio':        '149,000',
        'precio_descuento': False,
        'precio_normal': '149,000',
        'descuento':     0,
        'ranking':       27,
    },
    'hexer': {
        'slug':          'hexer',
        'nombre':        'Western Hexer',
        'marca':         'Western Motorcycle Company',
        'marca_slug':    'western',
        'emoji':         '🔮',
        'categoria':     'Chopper',
        'clase':         'Moto',
        'descripcion':   'El Hexer es un chopper de estilo brujo, con líneas oscuras y un rugido de motor profundo.',
        'velocidad':     65,
        'aceleracion':   62,
        'manejo':        60,
        'frenado':       58,
        'velocidad_kmh': '140',
        'traccion':      'RWD',
        'asientos':      2,
        'personalizable': True,
        'disponible_en': 'Southern San Andreas Super Autos',
        'precio':        '15,000',
        'precio_descuento': False,
        'precio_normal': '15,000',
        'descuento':     0,
        'ranking':       29,
    },
    'sovereign': {
        'slug':          'sovereign',
        'nombre':        'Western Sovereign',
        'marca':         'Western Motorcycle Company',
        'marca_slug':    'western',
        'emoji':         '👑',
        'categoria':     'Cruiser',
        'clase':         'Moto',
        'descripcion':   'La Sovereign es la cruiser más elegante de Western. Inspirada en las cruisers americanas de lujo.',
        'velocidad':     66,
        'aceleracion':   63,
        'manejo':        62,
        'frenado':       59,
        'velocidad_kmh': '142',
        'traccion':      'RWD',
        'asientos':      2,
        'personalizable': True,
        'disponible_en': 'Southern San Andreas Super Autos',
        'precio':        '20,000',
        'precio_descuento': False,
        'precio_normal': '20,000',
        'descuento':     0,
        'ranking':       28,
    },
    'sanchez': {
        'slug':          'sanchez',
        'nombre':        'Maibatsu Sanchez',
        'marca':         'Maibatsu',
        'marca_slug':    'maibatsu',
        'emoji':         '🏔️',
        'categoria':     'Dirt Bike',
        'clase':         'Moto',
        'descripcion':   'La Sanchez es la dirt bike clásica de GTA Online. Barata, ligera y capaz de ir a donde ningún otro vehículo llega.',
        'velocidad':     60,
        'aceleracion':   72,
        'manejo':        78,
        'frenado':       55,
        'velocidad_kmh': '130',
        'traccion':      'AWD',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Southern San Andreas Super Autos',
        'precio':        '8,000',
        'precio_descuento': False,
        'precio_normal': '8,000',
        'descuento':     0,
        'ranking':       31,
    },
    'manchez-scout': {
        'slug':          'manchez-scout',
        'nombre':        'Western Manchez Scout',
        'marca':         'Western Motorcycle Company',
        'marca_slug':    'western',
        'emoji':         '🏕️',
        'categoria':     'Scout / Offroad',
        'clase':         'Moto',
        'descripcion':   'La Manchez Scout es una moto adventure-touring con capacidad offroad superior. Ideal para explorar el mapa entero.',
        'velocidad':     72,
        'aceleracion':   70,
        'manejo':        75,
        'frenado':       68,
        'velocidad_kmh': '155',
        'traccion':      'AWD',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Southern San Andreas Super Autos',
        'precio':        '225,000',
        'precio_descuento': False,
        'precio_normal': '225,000',
        'descuento':     0,
        'ranking':       20,
    },
    'zombie-bobber': {
        'slug':          'zombie-bobber',
        'nombre':        'Western Zombie Bobber',
        'marca':         'Western Motorcycle Company',
        'marca_slug':    'western',
        'emoji':         '🧟',
        'categoria':     'Chopper Custom',
        'clase':         'Moto',
        'descripcion':   'El Zombie Bobber es la variante bobber del Zombie Chopper. Más minimalista y con estilo old school.',
        'velocidad':     68,
        'aceleracion':   64,
        'manejo':        62,
        'frenado':       59,
        'velocidad_kmh': '144',
        'traccion':      'RWD',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Southern San Andreas Super Autos',
        'precio':        '149,000',
        'precio_descuento': False,
        'precio_normal': '149,000',
        'descuento':     0,
        'ranking':       26,
    },
    'oppressor-mk2': {
        'slug':          'oppressor-mk2',
        'nombre':        'Pegassi Oppressor MK II',
        'marca':         'Pegassi',
        'marca_slug':    'pegassi',
        'emoji':         '🚀',
        'categoria':     'Especial · Hover / Cohetes',
        'clase':         'Moto',
        'descripcion': (
            'El Oppressor MK II es la moto más controvertida de GTA Online. '
            'Capaz de volar gracias a sus turbinas, lanzar misiles teledirigidos y '
            'hacer infeliz a cualquiera que no lo tenga. Imprescindible para el griefer y el CEO por igual.'
        ),
        'velocidad':     80,
        'aceleracion':   82,
        'manejo':        60,
        'frenado':       55,
        'velocidad_kmh': '170',
        'traccion':      'Hover',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Warstock Cache & Carry / Terrorbyte',
        'precio':        '3,890,250',
        'precio_descuento': False,
        'precio_normal': '8,000,000',
        'descuento':     0,
        'ranking':       10,
    },
    # ── OFFROAD ──
    'outlaw': {
        'slug':          'outlaw',
        'nombre':        'Nagasaki Outlaw',
        'marca':         'Nagasaki',
        'marca_slug':    'nagasaki',
        'emoji':         '🏁',
        'categoria':     'Buggy / Offroad',
        'clase':         'Offroad',
        'descripcion':   'Buggy de dos plazas con tracción 4x4 y suspensión de competición. El Outlaw conquista cualquier terreno de San Andreas.',
        'velocidad':     75,
        'aceleracion':   78,
        'manejo':        72,
        'frenado':       68,
        'velocidad_kmh': '165',
        'traccion':      '4WD',
        'asientos':      2,
        'personalizable': True,
        'disponible_en': 'Southern San Andreas Super Autos',
        'precio':        '1,790,350',
        'precio_descuento': False,
        'precio_normal': '1,790,350',
        'descuento':     0,
        'ranking':       15,
    },
    'bifta': {
        'slug':          'bifta',
        'nombre':        'BF Bifta',
        'marca':         'BF',
        'marca_slug':    'nagasaki',
        'emoji':         '🌵',
        'categoria':     'Buggy / Dune',
        'clase':         'Offroad',
        'descripcion':   'Buggy ligero de dunas, perfecto para el desierto de Blaine County. Ágil y divertido.',
        'velocidad':     68,
        'aceleracion':   75,
        'manejo':        70,
        'frenado':       62,
        'velocidad_kmh': '148',
        'traccion':      'AWD',
        'asientos':      2,
        'personalizable': True,
        'disponible_en': 'Southern San Andreas Super Autos',
        'precio':        '400,000',
        'precio_descuento': False,
        'precio_normal': '400,000',
        'descuento':     0,
        'ranking':       18,
    },
    'blazer': {
        'slug':          'blazer',
        'nombre':        'Nagasaki Blazer',
        'marca':         'Nagasaki',
        'marca_slug':    'nagasaki',
        'emoji':         '🔥',
        'categoria':     'ATV',
        'clase':         'Offroad',
        'descripcion':   'El ATV clásico de GTA Online. Barato, ágil y capaz de ir a cualquier lugar. Ideal para principiantes.',
        'velocidad':     55,
        'aceleracion':   65,
        'manejo':        72,
        'frenado':       58,
        'velocidad_kmh': '120',
        'traccion':      'AWD',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Southern San Andreas Super Autos',
        'precio':        '8,000',
        'precio_descuento': False,
        'precio_normal': '8,000',
        'descuento':     0,
        'ranking':       40,
    },
    'desert-raid': {
        'slug':          'desert-raid',
        'nombre':        'BF Desert Raid',
        'marca':         'BF',
        'marca_slug':    'nagasaki',
        'emoji':         '🏜️',
        'categoria':     'Rally / Desert',
        'clase':         'Offroad',
        'descripcion':   'Buggy de rally para el desierto. Con suspensión de alto rendimiento y motor V8 trasero.',
        'velocidad':     72,
        'aceleracion':   74,
        'manejo':        68,
        'frenado':       65,
        'velocidad_kmh': '158',
        'traccion':      'RWD',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Southern San Andreas Super Autos',
        'precio':        '2,118,750',
        'precio_descuento': False,
        'precio_normal': '2,118,750',
        'descuento':     0,
        'ranking':       16,
    },
    'inductor': {
        'slug':          'inductor',
        'nombre':        'Declasse Inductor',
        'marca':         'Declasse',
        'marca_slug':    'nagasaki',
        'emoji':         '⚡',
        'categoria':     'Kart Eléctrico',
        'clase':         'Offroad',
        'descripcion':   'Kart eléctrico futurista disponible en las arenas. Velocidad sorprendente y manejo preciso.',
        'velocidad':     70,
        'aceleracion':   85,
        'manejo':        80,
        'frenado':       75,
        'velocidad_kmh': '152',
        'traccion':      'AWD',
        'asientos':      1,
        'personalizable': False,
        'disponible_en': 'Maze Bank Arena',
        'precio':        '1,515,000',
        'precio_descuento': False,
        'precio_normal': '1,515,000',
        'descuento':     0,
        'ranking':       17,
    },
    'blazer-aqua': {
        'slug':          'blazer-aqua',
        'nombre':        'Nagasaki Blazer Aqua',
        'marca':         'Nagasaki',
        'marca_slug':    'nagasaki',
        'emoji':         '🌊',
        'categoria':     'ATV Anfibio',
        'clase':         'Offroad',
        'descripcion':   'El único ATV anfibio de GTA Online. Circula en tierra y en agua con igual efectividad. Equipable con torpedos.',
        'velocidad':     58,
        'aceleracion':   62,
        'manejo':        65,
        'frenado':       55,
        'velocidad_kmh': '125',
        'traccion':      'AWD',
        'asientos':      1,
        'personalizable': True,
        'disponible_en': 'Warstock Cache & Carry',
        'precio':        '2,470,350',
        'precio_descuento': False,
        'precio_normal': '2,470,350',
        'descuento':     0,
        'ranking':       35,
    },
}

# Mapeo: qué motos pertenecen a cada marca
MARCA_MOTOS = {
    'western':  ['hakuchou-drag', 'hakuchou', 'deathbike', 'daemon', 'zombie-chopper',
                 'zombie-bobber', 'hexer', 'sovereign', 'manchez-scout'],
    'pegassi':  ['bati-801rr', 'bati-801', 'oppressor-mk2'],
    'nagasaki': ['shotaro', 'outlaw', 'blazer', 'blazer-aqua', 'desert-raid'],
    'maibatsu': ['sanchez'],
    'dinka':    ['vindicator'],
    'lcc':      ['double-t'],
    'shitzu':   ['vortex'],
    'principe': [],
}


# ─────────────────────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────────────────────

def get_marca(slug):
    """Retorna datos de una marca dado su slug. Retorna None si no existe."""
    from .db_sqlite import get_custom_marca
    return MARCAS_DATA.get(slug) or get_custom_marca(slug)


def get_moto(slug):
    """Retorna datos de una moto dado su slug. Retorna None si no existe."""
    from .db_sqlite import get_custom_moto, get_deleted_moto_slugs
    if slug in get_deleted_moto_slugs():
        return get_custom_moto(slug)
    return MOTOS_DATA.get(slug) or get_custom_moto(slug)


def get_motos_de_marca(marca_slug):
    """Retorna lista de motos que pertenecen a la marca indicada."""
    from .db_sqlite import get_custom_motos_by_marca, get_deleted_moto_slugs
    deleted = get_deleted_moto_slugs()
    slugs = MARCA_MOTOS.get(marca_slug, [])
    base_motos = [MOTOS_DATA[s] for s in slugs if s in MOTOS_DATA and s not in deleted]
    return base_motos + get_custom_motos_by_marca(marca_slug)


# ─────────────────────────────────────────────────────────────
#  VISTAS
# ─────────────────────────────────────────────────────────────

def inicio(request):
    """
    Página principal del sitio.
    Template: templates/inicio.html
    URL: /
    """
    context = {
        'page_title': 'Inicio',
    }
    return render(request, 'inicio.html', context)


def marcas(request):
    """
    Listado de todas las marcas disponibles en GTA Online.
    Template: templates/marcas.html
    URL: /marcas/
    """
    from django.shortcuts import redirect
    from .db_sqlite import add_custom_marca, delete_custom_marca, get_custom_marcas, update_custom_marca

    if request.method == 'POST' and request.session.get('user_email'):
        action = request.POST.get('action', 'add')
        if action == 'delete':
            slug = request.POST.get('slug', '').strip()
            if slug:
                delete_custom_marca(slug)
            return redirect('marcas')
        if action == 'edit':
            slug = request.POST.get('slug', '').strip()
            nombre = request.POST.get('nombre', '').strip()
            emoji = request.POST.get('emoji', '🏍️').strip()
            categoria = request.POST.get('categoria', '').strip()
            descripcion = request.POST.get('descripcion', '').strip()
            if slug and nombre and categoria and descripcion:
                update_custom_marca(slug, nombre, emoji, categoria, descripcion)
            return redirect('marcas')

        nombre = request.POST.get('nombre', '').strip()
        emoji = request.POST.get('emoji', '🏍️').strip()
        categoria = request.POST.get('categoria', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()
        if nombre and categoria and descripcion:
            add_custom_marca(
                nombre=nombre,
                emoji=emoji or '🏍️',
                categoria=categoria,
                descripcion=descripcion,
                created_by=request.session['user_email'],
            )
            return redirect('marcas')

    context = {
        'page_title': 'Marcas',
        'marcas': list(MARCAS_DATA.values()),
        'custom_marcas': get_custom_marcas(),
    }
    return render(request, 'marcas.html', context)


def marca_detalle(request, slug):
    """
    Página de detalle de una marca específica con todas sus motos.
    Template: templates/marca_detalle.html
    URL: /marcas/<slug>/
    """
    from django.shortcuts import redirect
    from .db_sqlite import add_custom_moto, delete_custom_moto, update_custom_moto

    marca = get_marca(slug)

    # Si la marca no existe, devuelve 404
    if not marca:
        from django.http import Http404
        raise Http404(f"Marca '{slug}' no encontrada.")

    if request.method == 'POST' and request.session.get('user_email'):
        action = request.POST.get('action', 'add')
        if action == 'delete_moto':
            moto_slug = request.POST.get('moto_slug', '').strip()
            if moto_slug:
                delete_custom_moto(moto_slug)
                if moto_slug in MOTOS_DATA:
                    from .db_sqlite import mark_moto_deleted
                    mark_moto_deleted(moto_slug)
            return redirect('marca_detalle', slug=slug)
        if action == 'edit_moto':
            moto_slug = request.POST.get('moto_slug', '').strip()
            nombre = request.POST.get('nombre', '').strip()
            categoria = request.POST.get('categoria', '').strip()
            descripcion = request.POST.get('descripcion', '').strip()
            velocidad = request.POST.get('velocidad', '').strip()
            manejo = request.POST.get('manejo', '').strip()
            aceleracion = request.POST.get('aceleracion', '85').strip()
            precio = request.POST.get('precio', '$0').strip()
            caracteristicas = request.POST.get('caracteristicas', '').strip()
            if moto_slug and nombre and descripcion:
                update_custom_moto(moto_slug, nombre, categoria, descripcion, velocidad, manejo, aceleracion, precio, caracteristicas)
            return redirect('marca_detalle', slug=slug)

        nombre = request.POST.get('nombre', '').strip()
        categoria = request.POST.get('categoria', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()
        velocidad = request.POST.get('velocidad', '').strip()
        manejo = request.POST.get('manejo', '').strip()
        aceleracion = request.POST.get('aceleracion', '85').strip()
        precio = request.POST.get('precio', '$0').strip()
        caracteristicas = request.POST.get('caracteristicas', '').strip()
        if nombre and descripcion:
            add_custom_moto(
                marca_slug=slug,
                nombre=nombre,
                categoria=categoria,
                descripcion=descripcion,
                velocidad=velocidad,
                manejo=manejo,
                aceleracion=aceleracion,
                precio=precio,
                caracteristicas=caracteristicas,
                created_by=request.session['user_email'],
            )
            return redirect('marca_detalle', slug=slug)

    motos = get_motos_de_marca(slug)

    context = {
        'page_title': marca['nombre'],
        'marca':      marca,
        'motos':      motos,
    }
    return render(request, 'marca_detalle.html', context)


def moto_detalle(request, slug):
    """
    Página de detalle individual de una moto.
    Template: templates/moto_detalle.html
    URL: /motos/<slug>/

    BACKEND HOOK: Reemplaza get_moto() con Moto.objects.get(slug=slug)
    cuando tengas el modelo Django definido.
    """
    moto = get_moto(slug)

    if not moto:
        from django.http import Http404
        raise Http404(f"Moto '{slug}' no encontrada.")

    context = {
        'page_title': moto['nombre'],
        'moto':       moto,
    }
    return render(request, 'moto_detalle.html', context)


def offroad(request):
    """
    Página de vehículos offroad (buggies, ATVs, etc.).
    Template: templates/offroad.html
    URL: /offroad/
    """
    from django.shortcuts import redirect
    from .db_sqlite import add_custom_offroad, delete_custom_offroad, get_custom_offroad, update_custom_offroad

    if request.method == 'POST' and request.session.get('user_email'):
        action = request.POST.get('action', 'add')
        if action == 'delete':
            off_slug = request.POST.get('slug', '').strip()
            if off_slug:
                delete_custom_offroad(off_slug)
            return redirect('offroad')
        if action == 'edit':
            off_slug = request.POST.get('slug', '').strip()
            nombre = request.POST.get('nombre', '').strip()
            categoria = request.POST.get('categoria', '').strip()
            descripcion = request.POST.get('descripcion', '').strip()
            velocidad = request.POST.get('velocidad', '').strip()
            manejo = request.POST.get('manejo', '').strip()
            precio = request.POST.get('precio', '$0').strip()
            caracteristicas = request.POST.get('caracteristicas', '').strip()
            if off_slug and nombre and descripcion:
                update_custom_offroad(off_slug, nombre, categoria, descripcion, velocidad, manejo, precio, caracteristicas)
            return redirect('offroad')

        nombre = request.POST.get('nombre', '').strip()
        categoria = request.POST.get('categoria', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()
        velocidad = request.POST.get('velocidad', '').strip()
        manejo = request.POST.get('manejo', '').strip()
        precio = request.POST.get('precio', '$0').strip()
        caracteristicas = request.POST.get('caracteristicas', '').strip()
        if nombre and descripcion:
            add_custom_offroad(
                nombre=nombre,
                categoria=categoria,
                descripcion=descripcion,
                velocidad=velocidad,
                manejo=manejo,
                precio=precio,
                caracteristicas=caracteristicas,
                created_by=request.session['user_email'],
            )
            return redirect('offroad')

    context = {
        'page_title': 'Offroad',
        'custom_offroad': get_custom_offroad(),
    }
    return render(request, 'offroad.html', context)


def preventa(request):
    """
    Página de preventa con countdown y lista de motos en oferta.
    Template: templates/preventa.html
    URL: /preventa/

    BACKEND HOOK: Conecta aquí tu lógica de formularios de reserva,
    integración de pagos o sistema de inventario.
    """
    context = {
        'page_title': 'Preventa',
    }
    return render(request, 'preventa.html', context)


def vision(request):
    """
    Página de visión corporativa ficticia de MotoVerse.
    Template: templates/vision.html
    URL: /vision/
    """
    context = {
        'page_title': 'Nuestra Visión',
    }
    return render(request, 'vision.html', context)


def comparacion(request):
    """
    Página de comparación entre motos de GTA Online y modelos del mundo real.
    Template: templates/comparacion.html
    URL: /comparacion/
    """
    from django.shortcuts import redirect
    from .db_sqlite import (
        add_comparacion_comentario,
        delete_comparacion_comentario,
        get_all_custom_motos,
        get_comparacion_comentarios,
        update_comparacion_comentario,
    )

    user_email = request.session.get('user_email')
    if request.method == 'POST' and user_email:
        action = request.POST.get('action', 'add_comment')
        if action == 'add_comment':
            comentario = request.POST.get('comentario', '').strip()
            if comentario:
                add_comparacion_comentario(user_email, comentario)
        elif action == 'edit_comment':
            comment_id = request.POST.get('comment_id', '').strip()
            comentario = request.POST.get('comentario', '').strip()
            if comment_id.isdigit() and comentario:
                update_comparacion_comentario(int(comment_id), user_email, comentario)
        elif action == 'delete_comment':
            comment_id = request.POST.get('comment_id', '').strip()
            if comment_id.isdigit():
                delete_comparacion_comentario(int(comment_id), user_email)
        return redirect('comparacion')

    motos_db = get_all_custom_motos()
    for m in motos_db:
        if not m.get('marca_nombre'):
            base_marca = MARCAS_DATA.get(m.get('marca_slug', ''))
            m['marca_nombre'] = base_marca['nombre'] if base_marca else m.get('marca_slug', '').title()
    context = {
        'page_title': 'Comparación',
        'motos_db': motos_db,
        'comentarios': get_comparacion_comentarios(),
    }
    return render(request, 'comparacion.html', context)


def redes(request):
    """
    Página de redes sociales de MotoVerse.
    Template: templates/redes.html
    URL: /redes/
    """
    context = {
        'page_title': 'Redes Sociales',
    }
    return render(request, 'redes.html', context)


def login_view(request):
    """
    Página de inicio de sesión y registro de MotoVerse.
    Template: templates/login.html
    URL: /login/
    """
    from .db_sqlite import register_user, verify_user

    context = {
        'page_title': 'Iniciar Sesión',
        'active_tab': 'login',
    }

    if request.method == 'POST':
        action = request.POST.get('action', 'login')
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        context['email'] = email

        if action == 'register':
            confirm_password = request.POST.get('confirm_password', '')
            if '@' not in email or not email.lower().endswith('.com'):
                context['error'] = 'El correo debe contener "@" y terminar en ".com".'
                context['active_tab'] = 'register'
            elif not email or len(password) < 8:
                context['error'] = 'Ingresa un correo válido y una contraseña de al menos 8 caracteres.'
                context['active_tab'] = 'register'
            elif password != confirm_password:
                context['error'] = 'Las contraseñas no coinciden.'
                context['active_tab'] = 'register'
            else:
                ok, message = register_user(email, password)
                if ok:
                    context['success'] = message
                    context['active_tab'] = 'login'
                else:
                    context['error'] = message
                    context['active_tab'] = 'register'
        else:
            remember = request.POST.get('remember') == 'on'
            if not email or len(password) < 8:
                context['error'] = 'Ingresa un correo válido y una contraseña de al menos 8 caracteres.'
            else:
                ok, message = verify_user(email, password, remember)
                if ok:
                    from django.shortcuts import redirect
                    request.session['user_email'] = email.lower()
                    return redirect('inicio')
                else:
                    context['error'] = message

    return render(request, 'login.html', context)


from django.views.decorators.csrf import csrf_exempt


@csrf_exempt
def toggle_favorito_view(request, slug):
    """
    Alterna una moto en favoritos para el usuario actual (o invitado).
    URL: /favoritos/toggle/<slug>/
    """
    from django.http import JsonResponse
    from .db_sqlite import toggle_favorito, get_favoritos

    if request.method != 'POST':
        return JsonResponse({'error': 'Método no permitido'}, status=405)

    user_email = request.session.get('user_email', 'invitado@motoverse.gta')
    is_fav = toggle_favorito(user_email, slug)
    return JsonResponse({
        'favorito': is_fav,
        'slug': slug,
        'favoritos': get_favoritos(user_email),
    })


def favoritos_lista_view(request):
    """Retorna la lista de favoritos del usuario actual en JSON."""
    from django.http import JsonResponse
    from .db_sqlite import get_favoritos

    user_email = request.session.get('user_email', 'invitado@motoverse.gta')
    return JsonResponse({'favoritos': get_favoritos(user_email)})


def logout_view(request):
    """Cierra la sesión del usuario actual."""
    from django.shortcuts import redirect

    request.session.pop('user_email', None)
    return redirect('inicio')




