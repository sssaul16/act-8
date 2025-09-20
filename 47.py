materias = {}
n = int(input("¿Cuántas materias quieres ingresar? "))

for i in range(n):
    nombre = input(f"\nNombre de la materia {i+1}: ")
    cantidad = int(input(f"¿Cuántas calificaciones tiene {nombre}? "))
    calificaciones = []

    for j in range(cantidad):
        nota = float(input(f"  Calificación {j+1}: "))
        calificaciones.append(nota)

    promedio = sum(calificaciones) / len(calificaciones)
    materias[nombre] = promedio

print("\n Promedios por materia:")
for materia, promedio in materias.items():
    print(f"- {materia}: {promedio:.2f}")