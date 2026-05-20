# Matriz del menú
menu = [
    ["Hamburguesa", "Comida Rapida", 25000],
    ["Pizza", "Comida Rapida", 32000],
    ["Ensalada", "Saludable", 18000],
    ["Pasta", "Italiana", 28000],
    ["Sushi", "Japonesa", 40000],
    ["Tacos", "Mexicana", 22000]
]

# Variables de promoción
categoria_objetivo = "Comida Rapida"
umbral_precio = 20000

# Función para calcular el precio final
def calcular_precio_final(categoria, precio):
    if categoria == categoria_objetivo and precio > umbral_precio:
        descuento = precio * 0.15
        return precio - descuento
    else:
        return precio

# Mostrar resultados
print("PROMOCIÓN DEL MENÚ\n")

for producto in menu:
    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print("Producto:", nombre)
    print("Categoria:", categoria)
    print("Precio Base:", precio_base)
    print("Precio Final:", round(precio_final, 2))
    print("-----------------------------")
