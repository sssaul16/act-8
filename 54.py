nombres = []
ahorros = []

n = int(input("¿Cuántos ahorradores quieres registrar? "))

for i in range(n):
    nombre = input(f"Nombre del ahorrador {i+1}: ")
    ahorro = float(input(f"Ahorro de {nombre} en pesos: "))
    
    nombres.append(nombre)
    ahorros.append(ahorro)

print("\nEvaluación de futuro financiero:")
for i in range(n):
    if ahorros[i] < 1000:
        print(f"{nombres[i]} no tendrás para tu futuro")
    elif ahorros[i] > 1_000_000:
        print(f"{nombres[i]} ya merito te retiras")