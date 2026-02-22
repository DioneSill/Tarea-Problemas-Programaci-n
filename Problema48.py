n = int(input("¿Cuántos productos quieres registrar? "))

nombres = []
claves = []
existencias = []


for i in range(n):
    print(" Producto", i)
    
    nombre = input("Nombre del producto: ")
    nombres.append(nombre)
    
    clave = input("Código de barras: ")
    claves.append(clave)
    
    cantidad = int(input("Cantidad en existencia: "))
    existencias.append(cantidad)

indice = int(input(" Ingresa el índice del producto que deseas buscar: "))

print("Información del producto:")
print("Nombre:", nombres[indice])
print("Clave:", claves[indice])
print("Existencia:", existencias[indice])