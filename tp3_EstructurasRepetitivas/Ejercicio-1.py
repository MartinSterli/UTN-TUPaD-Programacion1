# Ejercicio 1 — “Caja del Kiosco”

nombre = input("Como es tu nombre? ")

while not nombre.isalpha():
    print("El nombre solo debe contener letras, no debe contener espacios," \
    " valores numericos ni simbolos, intentalo de nuevo:")
    nombre = input("Como es tu nombre? ")

productos = input("Cuantos productos vas a comprar? ")
while not productos.isdigit() or productos == "0":
    print("Solo puedes ingresar valores numericos, intenta nuevamente")
    productos = input("Cuantos productos vas a comprar? ")

productos = int(productos)

totalSinDescuento = 0
totalConDescuento = 0
ahorroTotal = 0
promedioPorProducto = 0

for i in range(1, productos + 1):
    precio = input(f"Cuanto vale el producto numero {i}?: ")
    while not precio.isdigit() or precio == "0":
        print("Solo puedes ingresar valores numericos y que sean mayores a 0, intentalo de nuevo: ")
        precio = input(f"Cuanto vale el producto numero {i}?: ")

    precio = int(precio)
    totalSinDescuento = totalSinDescuento + precio

    descuento = input("El producto tiene descuento? S / N : ")

    while descuento.lower() != "s" and descuento.lower() != "n":
        print("Debes ingresar alguna de las opciones mencionadas! intentanlo de nuevo:")
        descuento = input("El producto tiene descuento? S / N : ")

    if descuento.lower() == "s":
        print(f"Con el descuento, el total de tu producto queda en: ${precio * 0.9}")
        ahorroTotal = ahorroTotal + precio * 0.1
        totalConDescuento = totalConDescuento + precio * 0.9
    else:
        totalConDescuento = totalConDescuento + precio
        print("No se ha aplicado ningun descuento")
    print(f"Producto {i} - Precio: ${precio} Descuento S/N: {descuento}")

promedioPorProducto = totalConDescuento / productos
print(f"Cliente: {nombre}\n"
f"Cantidad de Productos: {productos}\n"
f"Total sin Descuentos: ${totalSinDescuento}\n" \
f"Total con Descuentos: ${totalConDescuento}\n" \
f"Ahorro: ${ahorroTotal}\n" \
f"Promedio por producto: ${promedioPorProducto:.2f}\n")

# Para mostrar todos los productos al final, sería necesario almacenar los datos de cada uno.
# He estudiado JavaScript y sé que usando arrays (listas en Python) podría hacerlo,
# pero como aún no hemos visto ese tema en clase, opté por mostrar cada producto dentro del bucle.
