n = int(input("¿Cuántos productos quieres registrar? "))

nombres = []
claves = []
existencias = []

for i in range(n):
    print("\nProducto", i)
    
    nombre = input("Nombre del producto: ")
    nombres.append(nombre)
    
    clave = input("Código de barras: ")
    claves.append(clave)
    
    cantidad = int(input("Cantidad en existencia: "))
    existencias.append(cantidad)

print(" 1. Buscar producto por índice")
print("2. Mostrar todos los productos")

opcion = int(input("Elige una opción: "))

if opcion == 1:
    indice = int(input("Ingresa el índice del producto: "))
    print(" Información del producto:")
    print("Nombre:", nombres[indice])
    print("Clave:", claves[indice])
    print("Existencia:", existencias[indice])

elif opcion == 2:
    productos = {}

    for i in range(n):
        productos[i] = {
            "Nombre": nombres[i],
            "Clave": claves[i],
            "Existencia": existencias[i]
        }

    print(" Todos los productos:")
    print(productos)