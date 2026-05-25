#nombre completo: Julieth Sharin Peñaranda pushaina
#codigo: 213022_348
#fecha: 2026/05/24
#prgrama: ingenieria en sistemas
#problema: 2

menu = [
    ["hamburguesa con queso", "comida rapida", 25000],
    ["pizza pepperoni", "comida rapida", 30000],
    ["ensalada cesar", "comida saludale", 18000],
    ["jugo de naranja natural", "bebida saludable", 12000],
    ["pasta", "italiana", 28000],
    ["lasagna", "italiana", 35000]
]

def calcular_precio_final(categoria, precio):
    
    categoria_objetivo = "italiana"
    umbral = 25000

    if categoria == categoria_objetivo and precio >umbral:
        descuento= precio * 0.15
        precio_final = precio - descuento
    else:
        precio_final = precio

    return precio_final

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio = producto[2]

    final = calcular_precio_final(categoria, precio)

    print("producto:", nombre)
    print("categoria:", categoria)
    print("precio_original", precio)
    print("precio_final", final)