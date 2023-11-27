from sys import argv
from json import load
from os.path import join
from servidor import Servidor


def determinar_parametros() -> tuple:
    with open(join('parametros_servidor.json'), 'r') as archivo:
        datos = load(archivo)

    return datos['host']


if __name__ == '__main__':
    try:
        argv[1]
    except (IndexError):
        print('DEBE INGRESAR EL NÚMERO DE PUERTO POR CONSOLA "python3 main.py PUERTO"')
    else:
        print('-----------------------------------------------------------------------')
        print('ESPERANDO QUE SE UNA UN CLIENTE ')
        argumento = argv[1]
        if not argumento.isdigit():
            raise TypeError('DEBE INGRESAR UN PUERTO VÁLIDO')

        host = determinar_parametros()
        puerto = int(argv[1])
        servidor = Servidor(puerto, host)
