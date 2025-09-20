def mostrar_menu():
    print("\nOpciones disponibles:")
    print("1. Agregar valores")
    print("2. Eliminar valores (por índice o por valor)")
    print("3. Ordenar la lista (modificar directamente)")
    print("4. Ordenar la lista (nueva lista ordenada)")
    print("5. Verificar si un elemento está en la lista")
    print("6. Mostrar estadísticas (solo para listas numéricas)")
    print("7. Mostrar lista actual")
    print("8. Salir")

tipo = input("¿Deseas crear una lista de números o de texto? (número/texto): ").strip().lower()
lista = []

while True:
    mostrar_menu()
    opcion = input("Selecciona una opción (1-8): ").strip()

    if opcion == "1":
        valor = input("Ingresa el valor a agregar: ")
        if tipo == "número":
            try:
                valor = float(valor)
            except ValueError:
                print("Valor inválido. Debe ser numérico.")
                continue
        lista.append(valor)
        print("Valor agregado.")

    elif opcion == "2":
        metodo = input("¿Eliminar por índice o por valor? (índice/valor): ").strip().lower()
        if metodo == "índice":
            try:
                idx = int(input("Ingresa el índice a eliminar: "))
                eliminado = lista.pop(idx)
                print(f"Se eliminó: {eliminado}")
            except (ValueError, IndexError):
                print("Índice inválido.")
        elif metodo == "valor":
            valor = input("Ingresa el valor a eliminar: ")
            if tipo == "número":
                try:
                    valor = float(valor)
                except ValueError:
                    print("Valor inválido.")
                    continue
            try:
                lista.remove(valor)
                print("Valor eliminado.")
            except ValueError:
                print("El valor no está en la lista.")

    elif opcion == "3":
        lista.sort()
        print("Lista ordenada (modificada directamente).")

    elif opcion == "4":
        nueva_lista = sorted(lista)
        print("Nueva lista ordenada:")
        print(nueva_lista)

    elif opcion == "5":
        elemento = input("Ingresa el elemento a buscar: ")
        if tipo == "número":
            try:
                elemento = float(elemento)
            except ValueError:
                print("Valor inválido.")
                continue
        indices = [i for i, val in enumerate(lista) if val == elemento]
        if indices:
            print(f"El elemento se encuentra en los índices: {indices}")
        else:
            print("Elemento no encontrado.")

    elif opcion == "6":
        if tipo != "número":
            print("Esta opción solo está disponible para listas numéricas.")
        else:
            if lista:
                print(f"Máximo: {max(lista)}")
                print(f"Mínimo: {min(lista)}")
                print(f"Suma: {sum(lista)}")
                print(f"Promedio: {sum(lista)/len(lista):.2f}")
            else:
                print("La lista está vacía.")

    elif opcion == "7":
        print("Lista actual:")
        print(lista)

    elif opcion == "8":
        print("Programa finalizado.")
        break

    else:
        print("Opción inválida. Intenta de nuevo.")