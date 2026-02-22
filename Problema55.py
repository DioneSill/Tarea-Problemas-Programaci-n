tipo = input("¿Quieres crear una lista de números o texto? (n/t): ")

lista = []

while True:
    print(" MENU")
    print("1. Agregar valor")
    print("2. Eliminar por índice")
    print("3. Eliminar por valor")
    print("4. Ordenar lista (modificar original)")
    print("5. Ordenar lista (nueva lista)")
    print("6. Buscar elemento y mostrar índices")
    if tipo == "n":
        print("7. Calcular máximo, mínimo, suma y promedio")
    print("0. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        if tipo == "n":
            valor = float(input("Ingresa número: "))
        else:
            valor = input("Ingresa texto: ")
        lista.append(valor)

    elif opcion == "2":
        indice = int(input("Ingresa índice: "))
        if 0 <= indice < len(lista):
            lista.pop(indice)
        else:
            print("Índice inválido")

    elif opcion == "3":
        valor = input("Valor a eliminar: ")
        if tipo == "n":
            valor = float(valor)
        if valor in lista:
            lista.remove(valor)
        else:
            print("No se encontró el valor")

    elif opcion == "4":
        lista.sort()
        print("Lista ordenada:", lista)

    elif opcion == "5":
        nueva = sorted(lista)
        print("Nueva lista ordenada:", nueva)

    elif opcion == "6":
        valor = input("Elemento a buscar: ")
        if tipo == "n":
            valor = float(valor)
        encontrados = []
        for i in range(len(lista)):
            if lista[i] == valor:
                encontrados.append(i)
        if encontrados:
            print("Se encontró en los índices:", encontrados)
        else:
            print("No se encontró")

    elif opcion == "7" and tipo == "n":
        if len(lista) > 0:
            print("Máximo:", max(lista))
            print("Mínimo:", min(lista))
            print("Suma:", sum(lista))
            print("Promedio:", sum(lista)/len(lista))
        else:
            print("Lista vacía")

    elif opcion == "0":
        break

    else:
        print("Opción inválida")