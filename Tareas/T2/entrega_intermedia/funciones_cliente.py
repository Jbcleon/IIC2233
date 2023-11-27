def validacion_formato(nombre: str) -> bool:
    '''Revisamos que sea alfanumérico'''
    if not nombre.isalnum():
        return False

    '''Revisamos que el largo del nombre cumpla las condiciones'''
    largo_nombre: int = len(nombre)
    if largo_nombre < 3 or largo_nombre > 16:
        return False

    '''Revisamos que contenga almenos una mayúscula'''
    if not any(caracter.isupper() for caracter in nombre):
        return False

    '''Revisamos que contenga almenos un número'''
    if not any(caracter.isdigit() for caracter in nombre):
        return False

    '''Si se cumplen se cumplen todas las condiciones retornamos True'''
    return True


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


def validar_direccion(laberinto: list[list], tecla: str) -> bool:
    filas = len(laberinto)
    columnas = len(laberinto[0])
    '''Obtenemos la posicion de Conejochico'''
    fila_conejo, columna_conejo = calcular_posicion_conejo(
        laberinto, filas, columnas)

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


def paredes_alrededor(fila_conejo: int, columna_conejo: int, laberinto: list[list]) -> dict:
    revision = dict()
    '''Revisamos arriba'''
    if fila_conejo-1 < 0:
        revision['Arriba'] = False
    else:
        celda = laberinto[fila_conejo-1][columna_conejo]
        revision['Arriba'] = not celda == 'P'

    '''Revisamos abajo'''
    if fila_conejo+1 > len(laberinto)-1:
        revision['Abajo'] = False
    else:
        celda = laberinto[fila_conejo+1][columna_conejo]
        revision['Abajo'] = not celda == 'P'

    '''Revisamos derecha'''
    if columna_conejo+1 > len(laberinto[0])-1:
        revision['Derecha'] = False
    else:
        celda = laberinto[fila_conejo][columna_conejo+1]
        revision['Derecha'] = not celda == 'P'

    '''Revisamos izquierda'''

    if columna_conejo-1 < 0:
        revision['Izquierda'] = False
    else:
        celda = laberinto[fila_conejo][columna_conejo-1]
        revision['Izquierda'] = not celda == 'P'

    return revision
