
def crear_videojuego(codigo, nombre, genero, precio):
    videojuego = {
        "codigo": codigo,
        "nombre": nombre,
        "genero": genero,
        "precio": precio,
        "plataformas": []
    }

    print("Videojuego creado:")
    print(videojuego)

    return videojuego


def listar_videojuegos(lista):
    if len(lista) == 0:
        print("No hay videojuegos registrados.")
    else:
        for videojuego in lista:
            mostrar_diccionario(videojuego)


def listar_nombres(lista):
    for i in range(len(lista)):
        print(i, "-", lista[i]["nombre"])


def mostrar_diccionario(dic):
    print("\nCodigo:", dic["codigo"])
    print("Nombre:", dic["nombre"])
    print("Genero:", dic["genero"])
    print("Precio:", dic["precio"])

    if len(dic["plataformas"]) == 0:
        print("No tiene plataformas registradas.")
    else:
        print("Plataformas:", dic["plataformas"])


def calcular_promedio(lista):
    if len(lista) == 0:
        return 0

    suma = 0

    for videojuego in lista:
        suma = suma + videojuego["precio"]

    promedio = suma / len(lista)

    return promedio
