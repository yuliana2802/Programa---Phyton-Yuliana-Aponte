inventario = [
    ["A101", "Teclado", 5, 10],
    ["A102", "Mouse", 12, 10],
    ["A103", "Monitor", 3, 8],
    ["A104", "USB", 20, 15],
    ["A105", "Audifonos", 2, 6]
]

def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual

    else:
        return 0

print("LISTA DE PEDIDOS")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("----------------------")
    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad_pedir)
