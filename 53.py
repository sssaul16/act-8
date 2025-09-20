datos = []

while True:
    entrada = input("Ingresa un dato: ")
    datos.append(entrada)
    
    continuar = input("¿Deseas ingresar otro dato? (sí/no): ").strip().lower()
    if continuar != "sí":
        break

print("\nLista ordenada de datos:")
for dato in sorted(datos):
    print(dato)