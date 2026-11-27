"""
Módulo conciertos: clases para gestionar conciertos, entradas y usuarios.
"""


# ---------------------------------------------------------------------------
# ENTRADAS
# ---------------------------------------------------------------------------

class Entrada:
    """Entrada general para un concierto. Es la clase base de todas las entradas."""

    def __init__(self, concierto):
        # Concierto al que da acceso la entrada (objeto de tipo Concierto)
        self.concierto = concierto

    def get_precio_total(self):
        # La entrada general cuesta exactamente el precio base del concierto
        return self.concierto.precio_base

    def __str__(self):
        return f"Entrada general para {self.concierto.artista} - {self.get_precio_total():.2f} €"


class EntradaGrada(Entrada):
    """Entrada de grada: tiene un asiento asignado y cuesta el precio base."""

    def __init__(self, concierto, asiento):
        # Reutilizamos el constructor de Entrada para guardar el concierto
        super().__init__(concierto)
        # Asiento asignado en la grada (por ejemplo, "1A")
        self.asiento = asiento

    def get_precio_total(self):
        # La grada no tiene recargo: precio base
        return self.concierto.precio_base

    def __str__(self):
        return f"Entrada de grada para {self.concierto.artista} - {self.get_precio_total():.2f} €"


class EntradaPista(Entrada):
    """Entrada de pista: cuesta el precio base más un 10 %."""

    def __init__(self, concierto, de_pie):
        super().__init__(concierto)
        # True si la entrada de pista es de pie
        self.de_pie = de_pie

    def get_precio_total(self):
        # Precio base + 10 %
        return round(self.concierto.precio_base * 1.10, 2)

    def __str__(self):
        return f"Entrada de pista para {self.concierto.artista} - {self.get_precio_total():.2f} €"


class EntradaVIP(Entrada):
    """Entrada VIP: recargo del 15 % sin consumición o del 20 % con consumición."""

    def __init__(self, concierto, incluye_consumicion):
        super().__init__(concierto)
        # True si la entrada VIP incluye consumición
        self.incluye_consumicion = incluye_consumicion

    def get_precio_total(self):
        # Con consumición +20 %, sin consumición +15 %
        if self.incluye_consumicion:
            return round(self.concierto.precio_base * 1.20, 2)
        return round(self.concierto.precio_base * 1.15, 2)

    def __str__(self):
        return f"Entrada VIP para {self.concierto.artista} - {self.get_precio_total():.2f} €"


# ---------------------------------------------------------------------------
# CONCIERTO
# ---------------------------------------------------------------------------

class Concierto:
    """Concierto de un artista en una ciudad, con su aforo y sus entradas vendidas."""

    def __init__(self, artista, ciudad, precio_base, aforo_maximo, activo=True):
        self.artista = artista
        self.ciudad = ciudad
        self.precio_base = float(precio_base)    # número decimal
        self.aforo_maximo = int(aforo_maximo)    # número entero
        self.entradas_vendidas = []              # lista de objetos Entrada
        self.activo = activo                     # si se pueden comprar entradas

    def calcular_recaudacion(self):
        # Suma el precio total de cada entrada, porque cada tipo tiene un precio distinto
        if len(self.entradas_vendidas) == 0:
            return 0.0
        recaudacion = 0.0
        for entrada in self.entradas_vendidas:
            recaudacion += entrada.get_precio_total()
        return recaudacion

    def calcular_precio_medio(self):
        # Precio medio = recaudación / número de entradas vendidas
        if len(self.entradas_vendidas) == 0:
            return 0.0
        return self.calcular_recaudacion() / len(self.entradas_vendidas)

    def entradas_disponibles(self):
        # Quedan entradas si se han vendido menos que el aforo máximo
        return len(self.entradas_vendidas) < self.aforo_maximo

    def __str__(self):
        return f"Concierto de {self.artista} en {self.ciudad}"


# ---------------------------------------------------------------------------
# USUARIO
# ---------------------------------------------------------------------------

class Usuario:
    """Usuario que compra entradas, asiste a conciertos y los valora."""

    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = int(edad)
        self.entradas_compradas = []      # lista de objetos Entrada
        self.conciertos_asistidos = set()  # set de objetos Concierto
        self.valoraciones = {}             # diccionario {Concierto: valoración (int)}

    def comprar_entrada(self, concierto, tipo_entrada):
        # 1. El concierto tiene que estar activo
        if not concierto.activo:
            raise Exception(f"No se puede comprar: el {concierto} no está activo.")

        # 2. El usuario no puede haber asistido ya a ese concierto
        if concierto in self.conciertos_asistidos:
            raise Exception(f"{self.nombre} ya ha asistido al {concierto}.")

        # 3. Tiene que quedar aforo
        if not concierto.entradas_disponibles():
            raise Exception(f"No quedan entradas disponibles para el {concierto}.")

        # 4. Se crea la entrada del tipo indicado (en minúsculas para aceptar "VIP", "vip"...)
        tipo = tipo_entrada.strip().lower()
        if tipo == "grada":
            entrada = EntradaGrada(concierto, "1A")
        elif tipo == "pista":
            entrada = EntradaPista(concierto, True)
        elif tipo == "vip":
            entrada = EntradaVIP(concierto, True)
        elif tipo == "general":
            entrada = Entrada(concierto)
        else:
            raise Exception(f"Tipo de entrada no válido: '{tipo_entrada}'. "
                            "Usa 'general', 'grada', 'pista' o 'vip'.")

        # 5. Se registra la venta en el concierto y en el usuario
        concierto.entradas_vendidas.append(entrada)
        self.entradas_compradas.append(entrada)
        self.conciertos_asistidos.add(concierto)
        return entrada

    def valorar(self, concierto, valoracion):
        # 1. Solo se pueden valorar conciertos a los que se ha asistido
        if concierto not in self.conciertos_asistidos:
            raise Exception(f"{self.nombre} no puede valorar el {concierto} porque no ha asistido.")

        # 2. La valoración tiene que estar entre 0 y 10
        if valoracion < 0 or valoracion > 10:
            raise Exception(f"La valoración debe estar entre 0 y 10 (recibido: {valoracion}).")

        # 3. Se añade o se sobrescribe la valoración de ese concierto
        self.valoraciones[concierto] = int(valoracion)

    def __str__(self):
        return f"{self.nombre} (ha asistido a {len(self.conciertos_asistidos)})"
