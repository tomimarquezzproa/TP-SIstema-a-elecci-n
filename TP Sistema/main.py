from gestor import *

lista_bd = []

while True:
    print("\n===== SISTEMA DE VIDEOJUEGOS =====")
    print("1. Crear videojuego")
    print("2. Listar videojuegos")
    print("3. Modificar precio")
    print("4. Buscar videojuego")
    print("5. Agregar plataforma")
    print("6. Calcular precio promedio")
    print("7. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        nombre = input("Ingrese el nombre: ")
        genero = input("Ingrese el genero: ")
        precio = float(input("Ingrese el precio: "))

        codigo = len(lista_bd) + 10000

        videojuego = crear_videojuego(codigo, nombre, genero, precio)

        lista_bd.append(videojuego)

    elif opcion == "2":
        listar_videojuegos(lista_bd)

    elif opcion == "3":
        listar_nombres(lista_bd)

        if len(lista_bd) > 0:
            id = int(input("Ingrese el ID: "))

            if id >= 0 and id < len(lista_bd):
                precio = float(input("Ingrese el nuevo precio: "))
                lista_bd[id]["precio"] = precio
                print("Precio modificado.")
            else:
                print("ID incorrecto.")

    elif opcion == "4":
        nombre = input("Ingrese el nombre a buscar: ")

        encontrado = False

        for videojuego in lista_bd:
            if videojuego["nombre"] == nombre:
                mostrar_diccionario(videojuego)
                encontrado = True

        if encontrado == False:
            print("Videojuego no encontrado.")

    elif opcion == "5":
        listar_nombres(lista_bd)

        if len(lista_bd) > 0:
            id = int(input("Ingrese el ID: "))

            if id >= 0 and id < len(lista_bd):
                plataforma = input("Ingrese la plataforma: ")

                lista_bd[id]["plataformas"].append(plataforma)

                print("Plataforma agregada.")
            else:
                print("ID incorrecto.")

    elif opcion == "6":
        promedio = calcular_promedio(lista_bd)
        print("El precio promedio es:", promedio)

    elif opcion == "7":
        print("Programa finalizado.")
        break

    else:
        print("Opcion incorrecta.")
