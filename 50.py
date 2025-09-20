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

def mostrar_producto(info, idx=None):
    if idx is not None:
        print(f" Índice {idx}")
    print(f"Nombre: {info['nombre']}")
    print(f"Código de barras: {info['clave']}")
    print(f"Existencias: {info['existencias']} piezas")

while True:
    print("Menú:")
    print("1. Buscar por índice")
    print("2. Buscar por nombre")
    print("3. Buscar por clave")
    print("4. Mostrar todos los productos")
    print("5. Salir")

    opcion = input("Selecciona una opción: ")

    if opcion == "1":
        try:
            indice = int(input(f"Ingresa el índice del producto (0 a {n-1}): "))
            if indice in productos:
                mostrar_producto(productos[indice], indice)
            else:
                print("Índice fuera de rango.")
        except ValueError:
            print("Entrada inválida.")
    
    elif opcion == "2":
        nombre_busqueda = input("Ingresa el nombre del producto: ").strip().lower()
        encontrados = [ (idx, info) for idx, info in productos.items() if info['nombre'].lower() == nombre_busqueda ]
        if encontrados:
            for idx, info in encontrados:
                mostrar_producto(info, idx)
        else:
            print("No se encontró ningún producto con ese nombre.")
    
    elif opcion == "3":
        clave_busqueda = input("Ingresa la clave del producto: ").strip()
        encontrados = [ (idx, info) for idx, info in productos.items() if info['clave'] == clave_busqueda ]
        if encontrados:
            for idx, info in encontrados:
                mostrar_producto(info, idx)
        else:
            print("No se encontró ningún producto con esa clave.")
    
    elif opcion == "4":
        print("Todos los productos almacenados:")
        for idx, info in productos.items():
            mostrar_producto(info, idx)
    
    elif opcion == "5":
        print("Saliendo del programa.")
        break
    
    else:
        print("Opción no válida. Intenta de nuevo.")