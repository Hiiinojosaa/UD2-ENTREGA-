"""
Módulo main: crea conciertos y usuarios, simula compras y valoraciones
y muestra las estadísticas de venta.
"""

from conciertos import Concierto, Usuario, EntradaGrada, EntradaPista, EntradaVIP


# ---------------------------------------------------------------------------
# 1. Crear 3 conciertos
# ---------------------------------------------------------------------------
concierto1 = Concierto("Rosalía", "Sevilla", 60.0, 100)
concierto2 = Concierto("Quevedo", "Madrid", 45.0, 80)
concierto3 = Concierto("Bad Gyal", "Barcelona", 50.0, 50)
conciertos = [concierto1, concierto2, concierto3]

print("=== CONCIERTOS ===")
for concierto in conciertos:
    print(concierto)

# ---------------------------------------------------------------------------
# 2. Crear 3 usuarios
# ---------------------------------------------------------------------------
usuario1 = Usuario("Luis", 20)
usuario2 = Usuario("Marta", 22)
usuario3 = Usuario("Carlos", 19)
usuarios = [usuario1, usuario2, usuario3]

# ---------------------------------------------------------------------------
# 3. Cada usuario compra entradas para 2 conciertos
# ---------------------------------------------------------------------------
print("\n=== COMPRAS ===")
compras = [
    (usuario1, concierto1, "pista"),
    (usuario1, concierto2, "vip"),
    (usuario2, concierto1, "grada"),
    (usuario2, concierto2, "pista"),
    (usuario3, concierto1, "vip"),
    (usuario3, concierto3, "grada"),
]
for usuario, concierto, tipo in compras:
    try:
        entrada = usuario.comprar_entrada(concierto, tipo)
        print(f"{usuario.nombre} compra: {entrada}")
    except Exception as error:
        print(f"Error: {error}")

# ---------------------------------------------------------------------------
# 4. Cada usuario valora 1 concierto
# ---------------------------------------------------------------------------
print("\n=== VALORACIONES ===")
valoraciones = [
    (usuario1, concierto1, 9),
    (usuario2, concierto2, 7),
    (usuario3, concierto3, 8),
]
for usuario, concierto, nota in valoraciones:
    try:
        usuario.valorar(concierto, nota)
        print(f"{usuario.nombre} valora el {concierto} con un {nota}")
    except Exception as error:
        print(f"Error: {error}")

# Comprobación de los errores (no cambian las estadísticas)
print("\n=== PRUEBAS DE ERRORES ===")
try:
    usuario1.comprar_entrada(concierto1, "grada")   # ya ha asistido a este concierto
except Exception as error:
    print(f"Error esperado: {error}")
try:
    usuario2.valorar(concierto3, 5)                  # no ha asistido a este concierto
except Exception as error:
    print(f"Error esperado: {error}")
try:
    usuario3.valorar(concierto1, 15)                 # valoración fuera de rango
except Exception as error:
    print(f"Error esperado: {error}")

print("\n=== USUARIOS ===")
for usuario in usuarios:
    print(usuario)
    # Entradas compradas y valoraciones de cada usuario
    for entrada in usuario.entradas_compradas:
        print(f"   - {entrada}")
    for concierto, nota in usuario.valoraciones.items():
        print(f"   - Valoración del {concierto}: {nota}/10")

# ---------------------------------------------------------------------------
# 5. Estadísticas de los 3 conciertos (calculadas con bucles)
# ---------------------------------------------------------------------------
total_entradas = 0
total_pista = 0
total_grada = 0
total_vip = 0
recaudacion_total = 0.0

concierto_mas_vendido = None
concierto_menos_vendido = None

for concierto in conciertos:
    vendidas = len(concierto.entradas_vendidas)

    # Número total de entradas y recaudación total
    total_entradas += vendidas
    recaudacion_total += concierto.calcular_recaudacion()

    # Entradas de cada tipo
    for entrada in concierto.entradas_vendidas:
        if isinstance(entrada, EntradaPista):
            total_pista += 1
        elif isinstance(entrada, EntradaGrada):
            total_grada += 1
        elif isinstance(entrada, EntradaVIP):
            total_vip += 1

    # Concierto con más y con menos entradas vendidas
    if concierto_mas_vendido is None or vendidas > len(concierto_mas_vendido.entradas_vendidas):
        concierto_mas_vendido = concierto
    if concierto_menos_vendido is None or vendidas < len(concierto_menos_vendido.entradas_vendidas):
        concierto_menos_vendido = concierto

# Precio medio de todas las entradas de los 3 conciertos (recaudación total / entradas totales)
if total_entradas > 0:
    precio_medio = recaudacion_total / total_entradas
else:
    precio_medio = 0.0

print("\n=== ESTADÍSTICAS ===")
print(f"Entradas vendidas en total: {total_entradas}")
print(f"Entradas por tipo -> Pista: {total_pista} | Grada: {total_grada} | VIP: {total_vip}")
print(f"Recaudación total: {recaudacion_total:.2f} €")
print(f"Precio medio de todas las entradas: {precio_medio:.2f} €")


def texto_entradas(numero):
    """Devuelve '1 entrada' o 'N entradas' según el número."""
    return "1 entrada" if numero == 1 else f"{numero} entradas"


print(f"Concierto con más entradas vendidas: {concierto_mas_vendido} "
      f"({texto_entradas(len(concierto_mas_vendido.entradas_vendidas))})")
print(f"Concierto con menos entradas vendidas: {concierto_menos_vendido} "
      f"({texto_entradas(len(concierto_menos_vendido.entradas_vendidas))})")
