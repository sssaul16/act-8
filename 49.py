nombres = []
claves = []
existencias = []

productos = {}

n = int(input("¿Cuántos productos deseas ingresar? "))

for i in range(n):
    print(f"\nProducto #{i+1}")
    nombre = input("Nombre del producto: ")
    clave = input("Código de barras: ")
    cantidad = int(input("Cantidad en existencia: "))

    nombres.append(nombre)
    claves.append(clave)
    existencias.append(cantidad)

    productos[i] = {
        "nombre": nombre,
        "clave": clave,
        "existencias": cantidad
    }

while True:
    print(" Menú:")
    print("1. Consultar producto por índice")
    print("2. Mostrar todos los productos")
    print("3. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        try:
            indice = int(input(f"Ingresa el índice del producto (0 a {n-1}): "))
            if 0 <= indice < n:
                print("Información del producto:")
                print(f"- Nombre: {nombres[indice]}")
                print(f"- Código de barras: {claves[indice]}")
                print(f"- Existencias: {existencias[indice]} piezas")
            else:
                print("Índice fuera de rango.")
        except ValueError:
            print("Entrada inválida.")
    elif opcion == "2":
        print("Todos los productos almacenados:")
        for idx, info in productos.items():
            print(f" Índice {idx}")
            print(f"  - Nombre: {info['nombre']}")
            print(f"  - Código de barras: {info['clave']}")
            print(f"  - Existencias: {info['existencias']} piezas")
    elif opcion == "3":
        print("Saliendo del programa.")
        break
    else:
        print("Opción no válida. Intenta de nuevo.")