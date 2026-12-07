# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 3: Control de inventario y reabastecimiento
# Estudiante: Juan David Gómez Gómez

def calcular_pedido(stock_actual, stock_minimo):
  """Determina la cantidad exacta a pedir de un artículo.

    Si el stock actual es menor al mínimo requerido, retorna la diferencia.
    De lo contrario, retorna 0.
    """
  if stock_actual < stock_minimo:
    cantidad_pedir = stock_minimo - stock_actual
  else:
    cantidad_pedir = 0
  return cantidad_pedir


def main():
  # Matriz con formato: [Código, Nombre del artículo, Stock actual, Stock mínimo requerido]
  inventario = [
      ["ART01", "Teclado Mecánico", 5, 15],
      ["ART02", "Mouse Inalámbrico", 20, 15],
      ["ART03", "Monitor 24 pulgadas", 8, 10],
      ["ART04", "Cable HDMI 2m", 30, 30],
      ["ART05", "Memoria USB 64GB", 4, 12],
      ["ART06", "Audífonos Diadema", 12, 10],
  ]

  print("=== INFORME DE REABASTECIMIENTO DE INVENTARIO ===\n")

  # Recorremos cada fila de la matriz
  for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llamamos a la función para calcular el pedido
    a_pedir = calcular_pedido(stock_actual, stock_minimo)

    print(
        f"Artículo: {nombre} ({codigo}) | Stock actual: {stock_actual} | Mínimo:"
        f" {stock_minimo} -> Cantidad a pedir: {a_pedir}"
    )


if __name__ == "__main__":
  main()
  
