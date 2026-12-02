def crear_estudiante(legajo, nombre, curso):
    estudiante = {
        "legajo": legajo,
        "nombre": nombre,
        "curso": curso,
        "notas": [],
        "materias": []
    }

    print("Estudiante creado correctamente:")
    print("Legajo:", estudiante["legajo"])
    print("Nombre:", estudiante["nombre"])
    print("Curso:", estudiante["curso"])

    return estudiante


def listar_estudiantes(lista):
    if len(lista) == 0:
        print("No hay estudiantes registrados.")
    else:
        for estudiante in lista:
            mostrar_diccionario(estudiante)


def listar_nombres(lista):
    if len(lista) == 0:
        print("No hay estudiantes registrados.")
    else:
        for i in range(len(lista)):
            print(i, "-", lista[i]["nombre"])


def mostrar_diccionario(d):
    print("Legajo:", d["legajo"])
    print("Nombre:", d["nombre"])
    print("Curso:", d["curso"])

    if len(d["notas"]) == 0:
        print("No tiene notas cargadas.")
    else:
        print("Notas:", d["notas"])

    if len(d["materias"]) == 0:
        print("No tiene materias cargadas.")
    else:
        print("Materias:", d["materias"])



def calcularPromedioLista(lista):
    if len(lista) == 0:
        print("El estudiante no tiene notas cargadas.")
        return 0

    suma = 0

    for nota in lista:
        suma = suma + nota

    promedio = suma / len(lista)

    return promedio