nombres = []
claves = []
existencias = []

n = int(input("¿Cuántos productos deseas ingresar? "))

for i in range(n):
    print(f"\nProducto #{i+1}")
    nombre = input("Nombre del producto: ")
    clave = input("Código de barras: ")
    cantidad = int(input("Cantidad en existencia: "))

    nombres.append(nombre)
    claves.append(clave)
    existencias.append(cantidad)

while True:
    try:
        indice = int(input(f" Ingresa el índice del producto que deseas consultar (0 a {n-1}): "))
        if 0 <= indice < n:
            print(" Información del producto:")
            print(f"Nombre: {nombres[indice]}")
            print(f"Código de barras: {claves[indice]}")
            print(f"Existencias: {existencias[indice]} piezas")
            break
        else:
            print("Índice fuera de rango. Intenta nuevamente.")
    except ValueError:
        print("Por favor ingresa un número válido.")