from os.path import join
from utils.loader import cargar_items
from utils.pretty_print import (
    print_opciones_menu,
    print_usuario,
    print_salida,
    print_canasta,
    print_items,
    print_opcion_invalida
)
from entities import Usuario

# Se define la función menu


def menu():
    # Se cargan los item utilizando la función del modulo importado
    items = cargar_items()

    # Se imprimen las opciones del menu con la función print_ocpiones_menu
    print_opciones_menu()

    # Se solicita al usuario que ingrese una opción
    opcion = input('Seleccione una opción')
    while opcion != 'e':
        if opcion == 'a':
            sub = input('¿Posee suscripción? [Y/N]')
            if sub == 'Y':
                usuario = Usuario(True)
            else:
                usuario = Usuario(False)
            print_usuario(usuario)

        elif opcion == 'b':
            # Mostramos al usuario todos los items disponibles
            print_items(items)
            # Consultamos el item que quiere agregar
            indice = int(
                input('Ingrese el indice del item que quiere agregar a la compra'))
            # Agregamos a la canasta
            usuario.agregar_item(items[indice-1])
            # Eliminamos el item de la lista de todos los items que aún se pueden comprar
            items.pop(indice-1)
        elif opcion == 'c':
            print_canasta(usuario)
        elif opcion == 'd':
            usuario.comprar()
            print_usuario(usuario)
        else:
            # Se debe indicar que la opción ingresada no es válida
            print_opcion_invalida()

        # Mostramos las opciones nuevamente
        print_opciones_menu()
        # Solicitamos al usuario que selecciones otra opción
        opcion = input('Seleccione una opción')
    print_salida()


# El siguiente código solo se ejecuta cuando este archivo es ejecutado
# directamente en la consola "python3 main.py"
if __name__ == "__main__":
    menu()
