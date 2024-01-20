from PyQt6.QtWidgets import QApplication
from sys import __excepthook__, argv, exit
from json import load
from os.path import join
from cliente import Cliente


def determinar_parametros() -> tuple:
    with open(join('parametros_cliente.json'), 'r') as archivo:
        datos = load(archivo)

    return datos['host']


if __name__ == "__main__":

    def hook(type_, value, traceback):
        print(type_)
        print(traceback)

    try:
        argv[1]
    except (IndexError):
        print('DEBE INGRESAR EL NÚMERO DE PUERTO POR CONSOLA "python3 main.py PUERTO"')
    else:
        app = QApplication([])
        __excepthook__ = hook

        argumento = argv[1]
        if not argumento.isdigit():
            raise TypeError('DEBE INGRESAR UN PUERTO VÁLIDO')

        host = determinar_parametros()
        puerto = int(argv[1])
        servidor = Cliente(puerto, host)

        exit(app.exec())
