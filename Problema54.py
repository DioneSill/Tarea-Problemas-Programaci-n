n = int(input("¿Cuántos ahorradores hay? "))

nombres = []
ahorros = []

for i in range(n):
    nombre = input("Nombre: ")
    nombres.append(nombre)
    
    ahorro = float(input("Cantidad ahorrada: "))
    ahorros.append(ahorro)

print(" Resultados:")
for i in range(n):
    if ahorros[i] < 1000:
        print(nombres[i], "no tendrás para tu futuro")
    elif ahorros[i] > 1000000:
        print(nombres[i], "ya merito te retiras")