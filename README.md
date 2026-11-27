# Gestión de conciertos (Python, POO)

Aplicación para gestionar conciertos, entradas y usuarios.

- `conciertos.py`: clases `Entrada`, `EntradaGrada`, `EntradaPista`, `EntradaVIP`, `Concierto` y `Usuario`.
- `main.py`: crea 3 conciertos y 3 usuarios, simula las compras y las valoraciones y muestra las estadísticas.

## Cómo ejecutarlo

```bash
python main.py
```

## Rúbrica: dónde se cumple cada punto

| Criterio | Dónde está |
|---|---|
| Clase `Entrada` y subclases (`EntradaGrada`, `EntradaPista`, `EntradaVIP`) con todos sus atributos y métodos, comentados | `conciertos.py`, sección ENTRADAS |
| Clase `Concierto` (`calcular_recaudacion`, `calcular_precio_medio`, `entradas_disponibles`, `__str__`), comentada | `conciertos.py`, sección CONCIERTO |
| Clase `Usuario` (`comprar_entrada` con sus 3 comprobaciones, `valorar` con sus 2 comprobaciones, `__str__`), comentada | `conciertos.py`, sección USUARIO |
| `main`: 3 conciertos, 3 usuarios, 2 compras por usuario y 1 valoración por usuario | `main.py`, apartados 1 a 4 |
| Estadísticas calculadas con bucles: entradas totales, entradas por tipo, recaudación total, precio medio, concierto con más y con menos entradas | `main.py`, apartado 5 |

Sin type hints, como indica el enunciado.

## Salida de ejemplo (estadísticas)

```
Entradas vendidas en total: 6
Entradas por tipo -> Pista: 2 | Grada: 2 | VIP: 2
Recaudación total: 351.50 €
Precio medio de todas las entradas: 58.58 €
Concierto con más entradas vendidas: Concierto de Rosalía en Sevilla (3 entradas)
Concierto con menos entradas vendidas: Concierto de Bad Gyal en Barcelona (1 entrada)
```
