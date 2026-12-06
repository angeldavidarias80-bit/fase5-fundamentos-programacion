# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Estudiante: Angel David Arias Afanador
# Programa: Ingeniería Electrónica - CEAD Acacías
# Problema 3: Herramienta de reabastecimiento de inventario


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """Evalúa si hay déficit de inventario y calcula las unidades exactas a solicitar."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_reporte_reabastecimiento(matriz_inventario):
    """Recorre la matriz de artículos, llama al cálculo e imprime el reporte."""
    print("=" * 58)
    print(f"{'NOMBRE DEL ARTÍCULO':<30} | {'CANTIDAD A PEDIR':>22}")
    print("=" * 58)

    for articulo in matriz_inventario:
        # Estructura de cada fila: [Código, Nombre, Stock actual, Stock mínimo]
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_solicitar = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print(f"{nombre:<30} | {cantidad_solicitar:>13} unidades")

    print("=" * 58)


def main():
    # Matriz de inventario con 6 artículos (supera el mínimo de 5 exigido)
    inventario = [
        ["ART-001", "Teclado Mecánico USB", 12, 20],
        ["ART-002", "Mouse Inalámbrico", 35, 30],
        ["ART-003", "Monitor LED 24 pulgadas", 8, 15],
        ["ART-004", "Cable HDMI 2.0", 50, 50],
        ["ART-005", "Disco Duro SSD 1TB", 5, 12],
        ["ART-006", "Memoria RAM DDR4 16GB", 18, 10],
    ]

    print("\nSISTEMA DE CONTROL Y REABASTECIMIENTO DE INVENTARIO\n")
    generar_reporte_reabastecimiento(inventario)


if __name__ == "__main__":
    main()
