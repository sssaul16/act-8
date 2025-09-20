numeros = []

for i in range(10):
    dato = float(input(f"Ingrese el número {i+1}: "))
    numeros.append(dato)

print("Números elevados al cuadrado:")
for num in numeros:
    print(f"{num} = {num ** 2}")
