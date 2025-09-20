productos = []
precios = []
ventas = []

for i in range(5):
    nombre = input(f"Nombre del producto {i+1}: ")
    precio = float(input(f"Precio de {nombre}: "))
    venta = int(input(f"Ventas de {nombre}: "))
    
    productos.append(nombre)
    precios.append(precio)
    ventas.append(venta)

print("\n Reporte de ingresos por producto:")
print(f"{'Producto':<15}{'Precio':<10}{'Ventas':<10}{'Ingreso':<10}")
print("-" * 45)

for i in range(5):
    ingreso = precios[i] * ventas[i]
    print(f"{productos[i]:<15}{precios[i]:<10.2f}{ventas[i]:<10}{ingreso:<10.2f}")