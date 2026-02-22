nombres = []
precios = []
ventas = []

for i in range(5):
    print(" Producto", i+1)
    
    nombres.append(input("Nombre: "))
    precios.append(float(input("Precio: ")))
    ventas.append(int(input("Cantidad vendida: ")))

print(" Reporte Ventas")
for i in range(5):
    ingreso = precios[i] * ventas[i]
    print("Producto:", nombres[i],
          " Precio:", precios[i],
          " Ventas:", ventas[i],
          " Ingreso:", ingreso)