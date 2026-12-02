from funciones import (
    crear_estudiante,
    listar_estudiantes,
    listar_nombres,
    calcularPromedioLista
)
lista_bd = []

while True:

    print("SISTEMA DE GESTIÓN ESCOLAR")
    print("1. Crear estudiante")
    print("2. Listar estudiantes")
    print("3. Ingresar nota a un estudiante")
    print("4. Calcular promedio individual")
    print("5. Agregar una materia a estudiante")
    print("6. Mostrar materias cursadas")
    print("7. Salir")

    opcion = input("Ingrese una opción: ")

    if opcion == "1":

        legajo = len(lista_bd) + 10000
        nombre = input("Ingrese el nombre: ")
        curso = input("Ingrese el curso: ")

        estudiante = crear_estudiante(legajo, nombre, curso)

        lista_bd.append(estudiante)

    elif opcion == "2":

        listar_estudiantes(lista_bd)

    elif opcion == "3":

        listar_nombres(lista_bd)

        if len(lista_bd) > 0:
            id_estudiante = int(input("Ingrese el ID del estudiante: "))
            nota = float(input("Ingrese la nota: "))

            lista_bd[id_estudiante]["notas"].append(nota)

            print("Nota agregada correctamente.")

    elif opcion == "4":

        listar_nombres(lista_bd)

        if len(lista_bd) > 0:
            id_estudiante = int(input("Ingrese el ID del estudiante: "))

            notas = lista_bd[id_estudiante]["notas"]

            promedio = calcularPromedioLista(notas)

            print("Promedio:", promedio)

    elif opcion == "5":

        listar_nombres(lista_bd)

        if len(lista_bd) > 0:
            id_estudiante = int(input("Ingrese el ID del estudiante: "))
            materia = input("Ingrese el nombre de la materia: ")

            lista_bd[id_estudiante]["materias"].append(materia)

            print("Materia agregada correctamente.")

    elif opcion == "6":

        listar_nombres(lista_bd)

        if len(lista_bd) > 0:
            id_estudiante = int(input("Ingrese el ID del estudiante: "))

            materias = lista_bd[id_estudiante]["materias"]

            if len(materias) == 0:
                print("El estudiante no tiene materias registradas.")
            else:
                for materia in materias:
                    print("-", materia)

    elif opcion == "7":
        break

    else:
        print("Opcion incorrecta")