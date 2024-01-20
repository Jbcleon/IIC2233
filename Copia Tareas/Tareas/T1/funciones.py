from pieza_explosiva import PiezaExplosiva
from clases import DiagonalesTotales
from clases import CeldasAfectadasHorizontal, CeldasAfectadasVertical, CeldasAfectadasReina


def revisar_vecinos(tablero: list, fila: int, columna: int,
                    filas_totales: int, columnas_totales: int) -> int:
    # Funcion que cuenta la cantidad de veciones de un peón
    # Inicializamos la variable peones
    peones = 0
    # Revisamos en el caso de buscar en una posición arriba en la columna y que este en el rango
    if columna-1 >= 0:
        if tablero[fila][columna-1] == 'PP':
            peones += 1
    # Revisamos en el caso de buscar en una posición abajo en la columna y que este en el rango
    if columna+1 < columnas_totales:
        if tablero[fila][columna+1] == 'PP':
            peones += 1
    # Revisamos en el caso de buscar en una posición a la left en la fila y que este en el rango
    if fila-1 >= 0:
        if tablero[fila-1][columna] == 'PP':
            peones += 1
    # Revisamos en el caso de buscar en una posición a la rigth en la fila y qque este en el rango
    if fila+1 < filas_totales:
        if tablero[fila+1][columna] == 'PP':
            peones += 1
    return peones


def revisar_alcance(pieza: str, fila: int, columna: int,
                    filas_totales: int, columnas_totales: int) -> bool:
    # Función encargada de comprobar si el alcance de la pieza quivale a las celdas a destruir
    # Inicializamos la variable verificacion en False
    verificacion: bool = False
    # Definimos el tipo de pieza_explosiva el cual corresponde al primer caracter del string
    tipo: str = pieza[0]
    piezas_a_destruir: int = int(pieza[1:])

    # Revisamos para el tipo horizontal
    if tipo == 'H':
        verificacion = True if columnas_totales >= piezas_a_destruir else False
    # Revisamos para el tipo vertical
    elif tipo == 'V':
        verificacion = True if filas_totales >= piezas_a_destruir else False
    # Revisamos para el tipo reina
    elif tipo == 'R':
        cantidad_diagonales = DiagonalesTotales(
            fila=fila, columna=columna, columnas_totales=columnas_totales,
            filas_totales=filas_totales)
        cantidad_diagonales.contar_diagonales()
        verificacion = True if cantidad_diagonales.diagonales+filas_totales + \
            columnas_totales-1 >= piezas_a_destruir else False
        # Se le resta 1 para no contar dos veces la posición de la pieza_explosiva en cuestión
        # la cual se cuenta en vertical y horizontal
    return verificacion


def crear_pieza_explosiva(pieza, fila, columna):
    # Esta función esta encargada de instanciar la Clase PiezaExplosiva y luego la retorna
    tipo: str = pieza[0]
    alcance: int = int(pieza[1:])
    return PiezaExplosiva(alcance=alcance, tipo=tipo, posicion=[fila, columna])


def obtener_informacion_tableros() -> list:
    # Función encargada de leer el archivo tableros.txt
    with open('tableros.txt', "rt") as archivo:
        informacion = archivo.readlines()
    informacion_tableros = []
    for linea in informacion:
        fila = linea.strip().split(',')
        informacion_tableros.append(fila)
    # Retorna una lista de listas con la información de cada tablero
    return informacion_tableros


def buscar_por_nombre_tablero(nombre: str) -> list:
    # Funcion encargada de buscar por nombre la información del tablero que corresponde
    informacion_tableros = obtener_informacion_tableros()
    for fila in informacion_tableros:
        for columna in fila:
            if nombre in columna:
                return fila


def crear_tablero_reemplazo(informacion_tablero: list) -> list:
    # Esta función esta encargada de recibir los datos de un tablero y construir este último
    # Inicializamos la variable tablero a retornar
    tablero = []
    # Se realiza un pop a la lista para sacar el nombre del tablero
    nombre: str = informacion_tablero.pop(0)
    # Se realiza un pop a la lista para obtener la cantidad de filas y quitar ese valor de la lista
    filas: int = int(informacion_tablero.pop(0))
    columnas: int = int(informacion_tablero.pop(0))
    for fila in range(filas):
        # Se inicializa la lista fila
        fila = []
        for columna in range(columnas):
            elemento = informacion_tablero.pop(0)
            fila.append(elemento)
        # Se agrega la fila al tablero a retornar
        tablero.append(fila)
    return tablero


def comprobar_celdas_afectadas(tablero: list, tipo: str, fila: int, columna: int):
    if tablero != []:
        if tipo == 'H':
            celdas_horizontal = CeldasAfectadasHorizontal(
                tablero=tablero, fila=fila, columna=columna)
            celdas_horizontal.celdas_afectadas_totales()
            cantidad_celdas_afectadas = celdas_horizontal.celdas+1
            # Se le suma uno para contar la celda en la que se encuentra la pieza explosiva
            return cantidad_celdas_afectadas

        elif tipo == 'V':
            celdas_vertical = CeldasAfectadasVertical(
                tablero=tablero, fila=fila, columna=columna)
            celdas_vertical.celdas_afectadas_totales()
            cantidad_celdas_afectadas = celdas_vertical.celdas + 1
            # Se le suma uno para contar la celda en la que se encuentra la pieza explosiva
            return cantidad_celdas_afectadas

        elif tipo == 'R':
            celdas_reina = CeldasAfectadasReina(
                tablero=tablero, fila=fila, columna=columna)
            celdas_reina.contar_celdas()
            cantidad_celdas_afectadas = celdas_reina.celdas + 1
            return cantidad_celdas_afectadas


def puedan_cumplir_regla_1(tablero: list, filas: int, columnas: int) -> bool:
    for fila in range(filas):
        for columna in range(columnas):
            elemento = tablero[fila][columna]
            if elemento != 'PP' and elemento != '--':
                tipo = tablero[fila][columna][0]
                alcance = int(tablero[fila][columna][1])
                celdas_afectadas = comprobar_celdas_afectadas(
                    tablero, tipo, fila, columna)
                # Si una pieza no cumple la regla 1 se retorna falso
                if alcance > celdas_afectadas:
                    return False
    return True


def cumplen_regla_3(tablero: list, filas: int, columnas: int) -> bool:
    for fila in range(filas):
        for columna in range(columnas):
            elemento = tablero[fila][columna]
            if elemento == 'PP':
                vecinos = revisar_vecinos(
                    tablero, fila, columna, filas, columnas)
                if vecinos > 1:
                    return False
    return True


def cumplan_regla_1(tablero: list, filas: int, columnas: int) -> bool:
    for fila in range(filas):
        for columna in range(columnas):
            elemento = tablero[fila][columna]
            if elemento != 'PP' and elemento != '--':
                tipo = tablero[fila][columna][0]
                alcance = int(tablero[fila][columna][1])
                celdas_afectadas = comprobar_celdas_afectadas(
                    tablero, tipo, fila, columna)
                # Si una pieza no cumple la regla 1 se retorna falso
                if alcance != celdas_afectadas:
                    return False
    return True


def celdas_afectadas_total(tablero: list):
    # Función encargada de contar las celdas afectadas totales entre todas las piezas explosivas
    filas = len(tablero)
    columnas = len(tablero[0])
    # Se inicializa la variable celdas totales
    celdas_afectadas_total = 0
    for fila in range(filas):
        for columna in range(columnas):
            elemento = tablero[fila][columna]
            if elemento != 'PP' and elemento != '--':
                tipo = tablero[fila][columna][0]
                celdas_afectadas_total += comprobar_celdas_afectadas(
                    tablero, tipo, fila, columna)
    return celdas_afectadas_total


def tablero_solucionado(tablero: list) -> list:
    filas = len(tablero)
    columnas = len(tablero[0])
    for fila in range(filas):
        for columna in range(columnas):
            elemento = tablero[fila][columna]
            if elemento == '--':
                # Calculamos celdas afectadas antes de agregar peon
                celdas_afectadas_inicial = celdas_afectadas_total(tablero)
                # Cambiar a peon
                tablero[fila][columna] = 'PP'
                # Calculamos celdas afectadas despues de agregar peón
                celdas_afectadas_final = celdas_afectadas_total(tablero)
                if celdas_afectadas_final < celdas_afectadas_inicial:
                    # Solo si la cantidad de celdas afectadas disminuye se agrega el peón
                    # Revisar que se cumpla regla 3
                    verificacion_peones = cumplen_regla_3(
                        tablero, filas, columnas)
                    # Revisar que las piezas con este peón agregado cumplan la regla 1
                    verificacion_piezas = puedan_cumplir_regla_1(
                        tablero, filas, columnas)
                    if verificacion_piezas == False or verificacion_peones == False:
                        tablero[fila][columna] = '--'
                else:
                    tablero[fila][columna] = '--'

    # Revisar que se cumpla la regla 1 para todas las piezas
    verificacion_piezas = cumplan_regla_1(tablero, filas, columnas)
    # Revisar que se cumpla la regla 3 para todos los peones
    verificacion_peones = cumplen_regla_3(
        tablero, filas, columnas)
    if verificacion_peones and verificacion_piezas:
        return tablero

    # Si no cumplen la regla 1 y 3 retornar lista vacia
    return []


# Funciones Menú


def mostras_opciones_menu() -> None:
    opciones = '''
    *** Menú de Acciones ***
    [1] Mostrar tablero
    [2] Limpiar tablero
    [3] Solucionar tablero
    [4] Salir del programa
    '''
    print(opciones)


def opcion_invalida() -> None:
    print("\n\nLa opción ingresada no es válida\n")
