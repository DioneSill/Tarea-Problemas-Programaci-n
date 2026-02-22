numeros = []

for i in range(10): #i es la posición de una lista
    n = int(input("Ingresa un número: "))
    numeros.append(n) #append() sirve para agregar un elemento al final de una lista.

for i in range(10):
    numeros[i] = numeros[i] ** 2 #Toma el elemento de cada posición y reemplazalo por el cuadrado

print(numeros)