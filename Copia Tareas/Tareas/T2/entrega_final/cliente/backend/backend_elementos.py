from PyQt6.QtCore import QObject


class BombaManzana(QObject):
    def __init__(self, x: int, y: int, id: int, tablero: list[list],
                 posicion_tablero: tuple, tipo: str) -> None:
        super().__init__()
        self.x = x
        self.y = y
        self.id = id
        self.tipo = tipo
        self.tablero = tablero
        self.posicion_tablero = posicion_tablero
        self.guardar_posicion_inicial()

    def guardar_posicion_inicial(self) -> None:
        '''Método encargado de setear los valores iniciales'''
        self.x_inicial = self.x
        self.y_inicial = self.y
        self.posicion_tablero_inicial = self.posicion_tablero

    def establecer_condiciones_iniciales(self) -> None:
        '''Método encargado de cambiar los valores a los iniciales guardados'''
        self.x = self.x_inicial
        self.y = self.y_inicial
        self.posicion_tablero = self.posicion_tablero_inicial


class Canon(QObject):
    def __init__(self, x: int, y: int, id: int, tipo: str, tablero: list[list],
                 posicion_tablero: tuple) -> None:
        super().__init__()
        self.x = x
        self.y = y
        self.id = id
        self.tablero = tablero
        self.posicion_tablero = posicion_tablero
        self.tipo = tipo
        self.guardar_posicion_inicial()

    def guardar_posicion_inicial(self) -> None:
        '''Método encargado de setear los valores iniciales'''
        self.x_inicial = self.x
        self.y_inicial = self.y
        self.posicion_tablero_inicial = self.posicion_tablero

    def establecer_condiciones_iniciales(self) -> None:
        '''Método encargado de cambiar los valores a los iniciales guardados'''
        self.x = self.x_inicial
        self.y = self.y_inicial
        self.posicion_tablero = self.posicion_tablero_inicial


class BombaCongelacion(QObject):
    def __init__(self, x: int, y: int, id: int, tablero: list[list],
                 posicion_tablero: tuple, tipo: str) -> None:
        super().__init__()
        self.x = x
        self.y = y
        self.id = id
        self.tipo = tipo
        self.tablero = tablero
        self.posicion_tablero = posicion_tablero
        self.guardar_posicion_inicial()

    def guardar_posicion_inicial(self) -> None:
        '''Método encargado de setear los valores iniciales'''
        self.x_inicial = self.x
        self.y_inicial = self.y
        self.posicion_tablero_inicial = self.posicion_tablero

    def establecer_condiciones_iniciales(self) -> None:
        '''Método encargado de cambiar los valores a los iniciales guardados'''
        self.x = self.x_inicial
        self.y = self.y_inicial
        self.posicion_tablero = self.posicion_tablero_inicial


class Explosion(QObject):
    def __init__(self, x: int, y: int, id: int, tablero: list[list],
                 posicion_tablero: tuple, tipo: str) -> None:
        super().__init__()
        self.x = x
        self.y = y
        self.id = id
        self.tipo = tipo
        self.tablero = tablero
        self.posicion_tablero = posicion_tablero
        self.guardar_posicion_inicial()

    def guardar_posicion_inicial(self) -> None:
        '''Método encargado de setear los valores iniciales'''
        self.x_inicial = self.x
        self.y_inicial = self.y
        self.posicion_tablero_inicial = self.posicion_tablero

    def establecer_condiciones_iniciales(self) -> None:
        '''Método encargado de cambiar los valores a los iniciales guardados'''
        self.x = self.x_inicial
        self.y = self.y_inicial
        self.posicion_tablero = self.posicion_tablero_inicial
