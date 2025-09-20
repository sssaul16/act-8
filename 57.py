lista = [10, 25, 30, 45, 60, 75, 90]

valor = input("Ingresa el valor que deseas buscar: ")

try:
    valor = float(valor)
except ValueError:
    pass  

encontrado = False
for i in range(len(lista)):
    if lista[i] == valor:
        print(f"Valor encontrado en el índice {i}")
        encontrado = True

if not encontrado:
    print("El valor no se encuentra en la lista.")