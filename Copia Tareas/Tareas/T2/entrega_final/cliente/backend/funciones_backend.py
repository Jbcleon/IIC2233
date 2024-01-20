from os import path
from copy import deepcopy


def riesgo_mortal(laberinto: list[list]) -> bool:
    filas: int = len(laberinto)
    columnas: int = len(laberinto[0])

    '''Obtenemos la posición de Conejochico'''
    fila_conejo, columna_conejo = calcular_posicion_conejo(
        laberinto, filas, columnas)

    '''Revisión horizontal'''
    revision_horizontal: bool = False
    for columna in range(columnas):
        celda = laberinto[fila_conejo][columna]
        if columna < columna_conejo:
            if celda == 'P':
                revision_horizontal = False
            elif celda == 'LH' or celda == 'CR':
                revision_horizontal = True
        if columna > columna_conejo:
            if celda == 'P':
                break
            elif celda == 'LH' or celda == 'CL':
                revision_horizontal = True

    '''Revisión vertical'''
    revision_vertical: bool = False
    for fila in range(filas):
        celda = laberinto[fila][columna_conejo]
        if fila < fila_conejo:
            if celda == 'P':
                revision_vertical = False
            elif celda == 'LV' or celda == 'CD':
                revision_vertical = True
        if fila > fila_conejo:
            if celda == 'P':
                break
            elif celda == 'LV' or celda == 'CU':
                revision_vertical = True

    if revision_vertical or revision_horizontal:
        return True
    return False


def usar_item(item: str, inventario: list) -> tuple[bool, list]:
    copia_inventario = inventario.copy()
    if item in inventario:
        copia_inventario.remove(item)
        return (True, copia_inventario)
    else:
        return (False, copia_inventario)


def calcular_puntaje(tiempo: int, vidas: int, cantidad_lobos: int, PUNTAJE_LOBO: int) -> float:
    if cantidad_lobos != 0:
        puntaje_nivel = round((tiempo*vidas)/(cantidad_lobos*PUNTAJE_LOBO), 2)
    else:
        puntaje_nivel = float(0)
    return puntaje_nivel


def validar_direccion(laberinto: list[list], tecla: str, posicion) -> bool:

    fila_conejo, columna_conejo = posicion
    revision = paredes_alrededor(fila_conejo, columna_conejo, laberinto)

    if tecla == 'W':
        '''Revisamos arriba'''
        return revision['Arriba']

    elif tecla == 'S':
        '''Revisamos abajo'''
        return revision['Abajo']

    elif tecla == 'D':
        '''Revisamos a la derecha'''
        return revision['Derecha']

    elif tecla == 'A':
        '''Revisamos a la izquierda'''
        return revision['Izquierda']


'''Funciones útiles'''


def calcular_posicion_conejo(laberinto: list[list], filas: int, columnas: int) -> tuple:
    for fila in range(filas):
        for columna in range(columnas):
            if laberinto[fila][columna] == 'C':
                posicion_conejo = (fila, columna)

    return posicion_conejo


def calcular_posicion_entrada(laberinto: list[list], filas: int, columnas: int) -> tuple:
    for fila in range(filas):
        for columna in range(columnas):
            if laberinto[fila][columna] == 'E':
                posicion_entrada = (fila, columna)
                return posicion_entrada


def paredes_alrededor(fila: int, columna: int, laberinto: list[list]) -> dict:
    revision = dict()
    '''Revisamos arriba'''
    if fila-1 < 0:
        revision['Arriba'] = False
    else:
        celda = laberinto[fila-1][columna]

        revision['Arriba'] = not celda == 'P' and not celda == 'E' and not celda in [
            'CU', 'CD', 'CL', 'CR']

    '''Revisamos abajo'''
    if fila+1 > len(laberinto)-1:
        revision['Abajo'] = False
    else:
        celda = laberinto[fila+1][columna]
        revision['Abajo'] = not celda == 'P' and not celda == 'E' and not celda in [
            'CU', 'CD', 'CL', 'CR']

    '''Revisamos derecha'''
    if columna+1 > len(laberinto[0])-1:
        revision['Derecha'] = False
    else:
        celda = laberinto[fila][columna+1]
        revision['Derecha'] = not celda == 'P' and not celda == 'E' and not celda in [
            'CU', 'CD', 'CL', 'CR']

    '''Revisamos izquierda'''

    if columna-1 < 0:
        revision['Izquierda'] = False
    else:
        celda = laberinto[fila][columna-1]
        revision['Izquierda'] = not celda == 'P' and not celda == 'E' and not celda in [
            'CU', 'CD', 'CL', 'CR']

    return revision


def leer_archivo_laberinto(nombre_laberinto: str):
    lista_laberinto = []
    path_archivo = path.join('assets', 'laberintos', f'{nombre_laberinto}')
    with open(path_archivo, 'r') as archivo_laberinto:
        contador = 0
        for linea in archivo_laberinto:
            contador += 1
            if contador <= 16:
                elementos = linea.strip().split(',')
                lista_laberinto.append(elementos)
    return lista_laberinto


def validar_direccion_elemento(laberinto: list[list], direccion: str, posicion: tuple) -> bool:
    fila = posicion[0]
    columna = posicion[1]
    revision = paredes_alrededor(fila, columna, laberinto)

    if direccion == 'W':
        '''Revisamos arriba'''
        return revision['Arriba']

    elif direccion == 'S':
        '''Revisamos abajo'''
        return revision['Abajo']

    elif direccion == 'D':
        '''Revisamos a la derecha'''
        return revision['Derecha']

    elif direccion == 'A':
        '''Revisamos a la izquierda'''
        return revision['Izquierda']


def calcular_movimientos(tablero: list[list], posicion: tuple, direccion) -> int:
    if direccion == 'arriba':
        contador = 0
        validacion = validar_direccion_elemento(tablero, 'W', posicion)
        while validacion:
            contador += 1
            posicion = (posicion[0]-1, posicion[1])
            validacion = validar_direccion_elemento(tablero, 'W', posicion)

    elif direccion == 'abajo':
        contador = 0
        validacion = validar_direccion_elemento(tablero, 'S', posicion)
        while validacion:
            contador += 1
            posicion = (posicion[0]+1, posicion[1])
            validacion = validar_direccion_elemento(tablero, 'S', posicion)

    elif direccion == 'izquierda':
        contador = 0
        validacion = validar_direccion_elemento(tablero, 'A', posicion)
        while validacion:
            contador += 1
            posicion = (posicion[0], posicion[1]-1)
            validacion = validar_direccion_elemento(tablero, 'A', posicion)

    elif direccion == 'derecha':
        contador = 0
        validacion = validar_direccion_elemento(tablero, 'D', posicion)
        while validacion:
            contador += 1
            posicion = (posicion[0], posicion[1]+1)
            validacion = validar_direccion_elemento(tablero, 'D', posicion)
    return contador


def calcular_celdas(tablero: list[list], posicion: tuple) -> list:
    lista_posiciones = []
    posicion_inicial = deepcopy(posicion)
    lista_posiciones.append(posicion_inicial)
    while True:
        validacion = validar_direccion_elemento(tablero, 'W', posicion)
        if validacion:
            posicion = (posicion[0]-1, posicion[1])
            lista_posiciones.append(posicion)
        else:
            break
    posicion = posicion_inicial
    while True:
        validacion = validar_direccion_elemento(tablero, 'S', posicion)
        if validacion:
            posicion = (posicion[0]+1, posicion[1])
            lista_posiciones.append(posicion)
        else:
            break

    posicion = posicion_inicial
    while True:
        validacion = validar_direccion_elemento(tablero, 'A', posicion)
        if validacion:
            posicion = (posicion[0], posicion[1]-1)
            lista_posiciones.append(posicion)
        else:
            break

    posicion = posicion_inicial
    while True:
        validacion = validar_direccion_elemento(tablero, 'D', posicion)
        if validacion:
            posicion = (posicion[0], posicion[1]+1)
            lista_posiciones.append(posicion)
        else:
            break

    return lista_posiciones
