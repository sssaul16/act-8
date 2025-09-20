n = int(input("¿Cuántos trabajadores quieres registrar? "))

nombres = []
asistencias = []

for i in range(n):
    nombre = input(f"Nombre del trabajador {i+1}: ")
    asistencia = int(input(f"¿{nombre} asistió? (1 = sí, 0 = no): "))
    
    nombres.append(nombre)
    asistencias.append(asistencia)

print("\nRegistro de asistencia:")
for i in range(n):
    estado = "asistió" if asistencias[i] == 1 else "no asistió"
    print(f"{nombres[i]} {estado} a trabajar")