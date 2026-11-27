"""
Módulo conciertos: clases para gestionar conciertos, entradas y usuarios.

Clases:
    - Entrada: entrada general (clase base).
    - EntradaGrada, EntradaPista, EntradaVIP: tipos de entrada que heredan de Entrada.
    - Concierto: concierto con su aforo y sus entradas vendidas.
    - Usuario: persona que compra entradas, asiste a conciertos y los valora.
"""


# ---------------------------------------------------------------------------
# ENTRADAS
# ---------------------------------------------------------------------------

class Entrada:
    """Entrada general para un concierto. Es la clase base de todas las entradas."""

    def __init__(self, concierto):
        """Crea una entrada para el concierto indicado."""
        # Concierto al que da acceso la entrada (objeto de tipo Concierto).
        # El precio base se obtiene del propio concierto.
        self.concierto = concierto

    def get_precio_total(self):
        """Devuelve el precio de la entrada general: el precio base del concierto."""
        return self.concierto.precio_base

    def __str__(self):
        """Devuelve: 'Entrada general para <artista> - <precio total> €'."""
        return f"Entrada general para {self.concierto.artista} - {self.get_precio_total():.2f} €"


class EntradaGrada(Entrada):
    """Entrada de grada (hereda de Entrada): tiene asiento asignado y cuesta el precio base."""

    def __init__(self, concierto, asiento):
        """Crea una entrada de grada para el concierto, con su asiento."""
        # Reutilizamos el constructor de la clase padre para guardar el concierto
        super().__init__(concierto)
        # Asiento asignado en la grada (cadena de texto, por ejemplo "1A")
        self.asiento = asiento

    def get_precio_total(self):
        """Devuelve el precio de la entrada de grada: el precio base, sin recargo."""
        return self.concierto.precio_base

    def __str__(self):
        """Devuelve: 'Entrada de grada para <artista> - <precio total> €'."""
        return f"Entrada de grada para {self.concierto.artista} - {self.get_precio_total():.2f} €"


class EntradaPista(Entrada):
    """Entrada de pista (hereda de Entrada): cuesta el precio base más un 10 %."""

    def __init__(self, concierto, de_pie):
        """Crea una entrada de pista para el concierto, indicando si es de pie."""
        super().__init__(concierto)
        # True si la entrada de pista es de pie (booleano)
        self.de_pie = de_pie

    def get_precio_total(self):
        """Devuelve el precio base más el 10 %, redondeado a 2 decimales."""
        return round(self.concierto.precio_base * 1.10, 2)

    def __str__(self):
        """Devuelve: 'Entrada de pista para <artista> - <precio total> €'."""
        return f"Entrada de pista para {self.concierto.artista} - {self.get_precio_total():.2f} €"


class EntradaVIP(Entrada):
    """Entrada VIP (hereda de Entrada): recargo del 15 % sin consumición o del 20 % con ella."""

    def __init__(self, concierto, incluye_consumicion):
        """Crea una entrada VIP para el concierto, indicando si incluye consumición."""
        super().__init__(concierto)
        # True si la entrada VIP incluye consumición (booleano)
        self.incluye_consumicion = incluye_consumicion

    def get_precio_total(self):
        """Devuelve el precio base +20 % si incluye consumición, o +15 % si no la incluye."""
        if self.incluye_consumicion:
            return round(self.concierto.precio_base * 1.20, 2)
        return round(self.concierto.precio_base * 1.15, 2)

    def __str__(self):
        """Devuelve: 'Entrada VIP para <artista> - <precio total> €'."""
        return f"Entrada VIP para {self.concierto.artista} - {self.get_precio_total():.2f} €"


# ---------------------------------------------------------------------------
# CONCIERTO
# ---------------------------------------------------------------------------

class Concierto:
    """Concierto de un artista en una ciudad, con su aforo y sus entradas vendidas."""

    def __init__(self, artista, ciudad, precio_base, aforo_maximo, activo=True):
        """Crea un concierto sin entradas vendidas. Por defecto está activo."""
        self.artista = artista                   # cadena de texto
        self.ciudad = ciudad                     # cadena de texto
        self.precio_base = float(precio_base)    # número decimal
        self.aforo_maximo = int(aforo_maximo)    # número entero
        self.entradas_vendidas = []              # lista de objetos Entrada
        self.activo = activo                     # booleano: si se pueden comprar entradas

    def calcular_recaudacion(self):
        """Devuelve el dinero total recaudado sumando el precio de cada entrada vendida.
        Si no hay entradas vendidas, devuelve 0.0."""
        if len(self.entradas_vendidas) == 0:
            return 0.0
        recaudacion = 0.0
        # Cada tipo de entrada tiene un precio distinto, así que se suma una a una
        for entrada in self.entradas_vendidas:
            recaudacion += entrada.get_precio_total()
        return recaudacion

    def calcular_precio_medio(self):
        """Devuelve el precio medio de las entradas vendidas (recaudación / nº de entradas).
        Si no hay entradas vendidas, devuelve 0.0."""
        if len(self.entradas_vendidas) == 0:
            return 0.0
        return self.calcular_recaudacion() / len(self.entradas_vendidas)

    def entradas_disponibles(self):
        """Devuelve True si quedan entradas (vendidas < aforo máximo) y False si no."""
        return len(self.entradas_vendidas) < self.aforo_maximo

    def __str__(self):
        """Devuelve: 'Concierto de <artista> en <ciudad>'."""
        return f"Concierto de {self.artista} en {self.ciudad}"


# ---------------------------------------------------------------------------
# USUARIO
# ---------------------------------------------------------------------------

class Usuario:
    """Usuario que compra entradas, asiste a conciertos y los valora."""

    def __init__(self, nombre, edad):
        """Crea un usuario sin entradas, sin conciertos asistidos y sin valoraciones."""
        self.nombre = nombre                # cadena de texto
        self.edad = int(edad)               # número entero
        self.entradas_compradas = []        # lista de objetos Entrada
        self.conciertos_asistidos = set()   # set de objetos Concierto
        self.valoraciones = {}              # diccionario {Concierto: valoración (entero)}

    def comprar_entrada(self, concierto, tipo_entrada):
        """Compra una entrada del tipo indicado ('general', 'grada', 'pista' o 'vip')
        para el concierto. Lanza una Exception si no se puede comprar."""
        # 1. El concierto tiene que estar activo
        if not concierto.activo:
            raise Exception(f"No se puede comprar: el {concierto} no está activo.")

        # 2. El usuario no puede haber asistido ya a ese concierto
        if concierto in self.conciertos_asistidos:
            raise Exception(f"{self.nombre} ya ha asistido al {concierto}.")

        # 3. Tiene que quedar aforo
        if not concierto.entradas_disponibles():
            raise Exception(f"No quedan entradas disponibles para el {concierto}.")

        # 4. Se crea la entrada del tipo indicado (se pasa a minúsculas para aceptar "VIP", "vip"...)
        tipo = tipo_entrada.strip().lower()
        if tipo == "grada":
            entrada = EntradaGrada(concierto, "1A")           # asiento '1A'
        elif tipo == "pista":
            entrada = EntradaPista(concierto, True)           # de_pie = True
        elif tipo == "vip":
            entrada = EntradaVIP(concierto, True)             # incluye_consumicion = True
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
        """Añade o modifica la valoración (de 0 a 10) de un concierto al que se ha asistido.
        Lanza una Exception si no ha asistido o si la valoración no está entre 0 y 10."""
        # 1. Solo se pueden valorar conciertos a los que se ha asistido
        if concierto not in self.conciertos_asistidos:
            raise Exception(f"{self.nombre} no puede valorar el {concierto} porque no ha asistido.")

        # 2. La valoración tiene que estar entre 0 y 10
        if valoracion < 0 or valoracion > 10:
            raise Exception(f"La valoración debe estar entre 0 y 10 (recibido: {valoracion}).")

        # 3. Se añade (o se sobrescribe si ya existía) la valoración de ese concierto
        self.valoraciones[concierto] = valoracion

    def __str__(self):
        """Devuelve: '<Nombre> (ha asistido a <número de conciertos asistidos>)'."""
        return f"{self.nombre} (ha asistido a {len(self.conciertos_asistidos)})"
