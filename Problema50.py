n = int(input("¿Cuántos productos quieres registrar? "))

nombres = []
claves = []
existencias = []

for i in range(n):
    print(" Producto", i)
    
    nombres.append(input("Nombre: "))
    claves.append(input("Clave: "))
    existencias.append(int(input("Existencia: ")))

print("1. Buscar por índice")
print("2. Buscar por nombre")
print("3. Buscar por clave")

opcion = int(input("Elige una opción: "))

if opcion == 1:
    indice = int(input("Ingresa el índice: "))
    print("Nombre:", nombres[indice])
    print("Clave:", claves[indice])
    print("Existencia:", existencias[indice])

elif opcion == 2:
    buscar = input("Ingresa el nombre del producto: ")
    
    for i in range(n):
        if nombres[i] == buscar:
            print("Nombre:", nombres[i])
            print("Clave:", claves[i])
            print("Existencia:", existencias[i])

elif opcion == 3:
    buscar = input("Ingresa la clave del producto: ")
    
    for i in range(n):
        if claves[i] == buscar:
            print("Nombre:", nombres[i])
            print("Clave:", claves[i])
            print("Existencia:", existencias[i])