from funciones import revisar_vecinos, revisar_alcance, crear_pieza_explosiva
from funciones import buscar_por_nombre_tablero, crear_tablero_reemplazo
from funciones import comprobar_celdas_afectadas, tablero_solucionado
from copy import deepcopy  # Para copiar y no modificar self.tablero


class Tablero:
    def __init__(self, tablero: list) -> None:
        # filas         #columnas
        self.dimensiones = [len(tablero), len(tablero[0])]
        self.tablero = tablero

    @property
    def desglose(self) -> list:
        # Utilizamos la función count() la cual se le entrega el elemento que se busca en cada list
        # y retorna la cantidad de veces que se repite
        cantidad_peones: int = 0
        cantidad_vacias: int = 0
        for fila in self.tablero:
            cantidad_peones += fila.count('PP')
            cantidad_vacias += fila.count('--')
        # Se obtienen las cantidades de peones y celdas vacias en el tablero sabiendo que
        # las restantes son piezas explosivas
        filas, columnas = self.dimensiones
        # Es decir, restando la cantidad que resulta de multiplicar las filas por las columnas
        # Con la cantidad de peones y vacias
        cantidad_piezas_explosivas = filas*columnas - cantidad_peones - cantidad_vacias
        lista_desglose = [cantidad_piezas_explosivas,
                          cantidad_peones, cantidad_vacias]
        return lista_desglose

    @property
    def peones_invalidos(self) -> int:
        # Inicializamos la variable que tendrá la cantidad de peones invalidos
        cantidad_invalidos: int = 0
        # Debemos ver para cada peón cuantos vecinos tiene en la lista de listas
        # Utilizamos el atributo dimensiones para definir las filas y columnas totales del tablero
        filas, columnas = self.dimensiones
        # Por lo que con dos for revisamos
        for fila in range(filas):
            for columna in range(columnas):
                # Revisamos si corresponde a un peon
                if self.tablero[fila][columna] == 'PP':
                    # Le entregamos a la función revisar_vecinos los parametros que necesita
                    vecinos: int = revisar_vecinos(
                        self.tablero, fila=fila, columna=columna, filas_totales=filas,
                        columnas_totales=columnas)
                    if vecinos > 1:  # Verificamos si la regla 3 no se cumple
                        cantidad_invalidos += 1
        return cantidad_invalidos

    @property
    def piezas_explosivas_invalidas(self) -> int:
        # Incicializamos la variable piezas invalidas
        piezas_invalidas: int = 0
        # Nuevamente se debe recorrer el tablero con dos for para revisar cada pieza explosiva
        filas, columnas = self.dimensiones
        for fila in range(filas):
            for columna in range(columnas):
                celda = self.tablero[fila][columna]
                if celda != 'PP' and celda != '--':
                    verificacion: bool = revisar_alcance(
                        celda, fila, columna, filas, columnas)
                    if verificacion == False:
                        piezas_invalidas += 1
        return piezas_invalidas

    @property
    def tablero_transformado(self) -> list:
        # Se copia el atributo self.tablero para que no sea modificado
        tablero_nuevo: list = deepcopy(self.tablero)
        # Nuevamente debemos recorrer el tablero para poder crear piezas_explosivas
        filas, columnas = self.dimensiones
        for fila in range(filas):
            for columna in range(columnas):
                celda = tablero_nuevo[fila][columna]
                if celda != 'PP' and celda != '--':
                    tablero_nuevo[fila][columna] = crear_pieza_explosiva(
                        celda, fila, columna)
        return tablero_nuevo

    # TODO: Completar este método
    def celdas_afectadas(self, fila: int, columna: int) -> int:
        elemento_en_celda: str = self.tablero[fila][columna]
        if elemento_en_celda == 'PP' or elemento_en_celda == '--':
            return -1
        else:
            # Se obtiene el tipo de pieza_explosiva
            tipo: str = elemento_en_celda[0]
            alcance: int = int(elemento_en_celda[1:])
            filas, columnas = self.dimensiones
            cantidad_celdas_afectadas = comprobar_celdas_afectadas(
                self.tablero, tipo, fila, columna)
            return cantidad_celdas_afectadas

    def limpiar(self) -> int:
        # Método encargado de sacar todos los peones del tablero
        # Debemos recorrer el tablero y cada peón reemplazarlo por una celda vacía
        filas, columnas = self.dimensiones
        for fila in range(filas):
            for columna in range(columnas):
                celda = self.tablero[fila][columna]
                if celda == 'PP':
                    self.tablero[fila][columna] = '--'
        return None

    def reemplazar(self, nombre_nuevo_tablero: str) -> bool:
        # Se inicializa la variable verifiacion en False
        verificacion: bool = False
        # Se obtiene la información correspondiente del tablero si es que este existe
        # A partir de la lista de listas creada de el archivo tableros.txt c
        informacion_tablero = buscar_por_nombre_tablero(nombre_nuevo_tablero)
        # Se verifica que exista información del tablero según el nombre dado
        if informacion_tablero != None:
            # Se obtienen la cantidad de filas y columnas
            # para actualizar el atributo self.dimensiones
            filas: int = int(informacion_tablero[1])
            columnas: int = int(informacion_tablero[2])
            self.dimensiones = [filas, columnas]
            # Se crea el tablero con la función crear_tablero_reemplazo del modulo funciones
            tablero = crear_tablero_reemplazo(informacion_tablero)
            self.tablero = tablero
            verificacion = True
        return verificacion

    def solucionar(self) -> list:
        if self.peones_invalidos != 0 or self.piezas_explosivas_invalidas != 0:
            return []
        tablero_a_solucionar = deepcopy(self.tablero)
        tablero_solucion = tablero_solucionado(tablero_a_solucionar)
        return tablero_solucion
