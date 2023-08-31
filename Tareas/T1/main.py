import sys
from funciones import mostras_opciones_menu, opcion_invalida, buscar_por_nombre_tablero
from tablero import Tablero
from imprimir_tablero import imprimir_tablero

# TODO: Completar


def menu(tablero_creado: list):

    # Se imprimen las opciones del menu con la función print_ocpiones_menu
    mostras_opciones_menu()

    # Se solicita al usuario que ingrese una opción
    opcion = input('\nIndique su opción (1,2,3 o 4): ')
    while opcion != '4':
        if opcion == '1':
            print(' ')
            imprimir_tablero(tablero_creado.tablero)

        elif opcion == '2':
            tablero_creado.limpiar()

        elif opcion == '3':
            tablero_solucionado = tablero_creado.solucionar()
            if len(tablero_solucionado) != 0:
                imprimir_tablero(tablero_solucionado)
            else:
                print([])

        else:
            # Se indica al usuario que la opción ingresada no es válida
            opcion_invalida()

        # Mostramos las opciones nuevamente
        mostras_opciones_menu()
        # Solicitamos al usuario que selecciones otra opción
        opcion = input('\nIndique su opción (1,2,3 o 4): ')


if __name__ == "__main__":
    # Intente hacer "python3 main.py hola mundo"
    print(' ')
    verificacion_nombre = False
    verificacion_nombre_tablero = False
    argumentos_por_consola = sys.argv
    if len(argumentos_por_consola) >= 3:
        nombre = argumentos_por_consola[1]
        nombre_tablero = argumentos_por_consola[2]
        if len(nombre) >= 4 and nombre.isalpha():
            verificacion_nombre = True
        else:
            print('El nombre ingresado es inválido')

        informacion_tablero = buscar_por_nombre_tablero(nombre_tablero)
        if informacion_tablero != None:
            verificacion_nombre_tablero = True
            # Se inicializa un objeto Tablero
            tablero_creado = Tablero([[]])
            tablero_creado.reemplazar(nombre_tablero)
        else:
            print('El tablero indicado no existe')

        if verificacion_nombre and verificacion_nombre_tablero:
            print(f'Hola {nombre}!')
            menu(tablero_creado)
    else:
        print(
            '''Ingresa tu nombre y luego el nombre del tablero 
            [ pyton3 (Tu nombre) \(Nombre del tablero)]''')
