n = int(input("¿Cuántos trabajadores hay? "))

nombres = []
asistencias = []

for i in range(n):
    nombre = input("Nombre del trabajador: ")
    nombres.append(nombre)
    
    asistencia = int(input("¿Asistió? (1 = Sí, 0 = No): "))
    asistencias.append(asistencia)

print("Resultados:")
for i in range(n):
    if asistencias[i] == 1:
        print(nombres[i], "asistió a trabajar")
    else:
        print(nombres[i], "no asistió a trabajar")