datos = []

while True:
    numero = float(input("Ingresa un dato: "))
    datos.append(numero)
    
    respuesta = input("¿Quieres agregar otro dato? (si/no): ")
    if respuesta.lower() == "no":
        break

datos.sort()

print("Lista ordenada:", datos)