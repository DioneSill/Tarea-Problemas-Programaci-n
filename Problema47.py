materias = []
promedios = []

n = int(input("¿Cuántas materias tienes? "))

for i in range(n):
    nombre = input("Nombre de la materia: ")
    materias.append(nombre)
    
    cantidad = int(input("¿Cuántas calificaciones tiene? "))
    suma = 0
    
    for j in range(cantidad):
        cal = float(input("Ingresa la calificación: "))
        suma = suma + cal
    
    promedio = suma / cantidad
    promedios.append(promedio)

print("Resultados:")
for i in range(n):
    print(materias[i], "Promedio:", promedios[i])