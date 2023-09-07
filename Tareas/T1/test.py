# para comprobar cosas

from tablero import Tablero
from funciones import tablero_solucionado
from time import time

if __name__ == '__main__':
    tab = Tablero([['--', '--', '--', '--', '--', '--', '--'],
                   ['--', '--', '--', '--', 'V2', '--', '--'],
                   ['--', '--', '--', '--', '--', '--', '--'],
                   ['--', '--', 'R10', '--', '--', '--', '--'],
                   ['--', '--', '--', '--', '--', '--', '--'],
                   ['--', '--', 'H4', '--', '--', '--', '--'],
                   ['--', '--', '--', '--', '--', '--', '--']])

    inicio = time()
    print('Resolviendo tablero...')
    a = tab.solucionar()
    print(a)
    final = time()

    print(f'Se demoro {final - inicio} segundos')
    print(f'Lo que equivale a {(final - inicio)/60} minutos')
