import typing
from PyQt6.QtCore import QObject, QThread, pyqtSignal
import time
from random import randint
# Se crea la clase Icono


class Icono(QThread):
    identificador = 1

    def __init__(self, x, y, tamaño, velocidad, senal_mover):
        super().__init__()

        self.id = Icono.identificador

        self.x = x
        self.y = y
        self.tamaño = tamaño
        self.velocidad = velocidad
        self.senal_mover = senal_mover

        self.direccion_x = 1
        self.direccion_y = 1
        self.correr = False

    def mover(self, posicion_x, posicion_y):
        # Se redefine dirección
        if posicion_x-self.x >= 0:
            self.direccion_x = 1
        else:
            self.direccion_x = -1

        if posicion_y-self.y >= 0:
            self.direccion_y = 1
        else:
            self.direccion_y = -1

        if self.x != posicion_x:
            self.x += self.direccion_x*self.velocidad
            if self.direccion_x == 1 and self.x > posicion_x:
                self.x = posicion_x
            elif self.direccion_x == -1 and self.x < posicion_x:
                self.x = posicion_x

        if self.y != posicion_y:
            self.y += self.direccion_y*self.velocidad

            if self.direccion_y == 1 and self.y > posicion_y:
                self.y = posicion_y
            elif self.direccion_y == -1 and self.y < posicion_y:
                self.y = posicion_y

        self.senal_mover.emit(self.id, self.x, self.y)

    def run(self):
        posicion_x = randint(0, 500-self.tamaño)
        posicion_y = randint(0, 500-self.tamaño)

        if self.x != posicion_x and self.y != posicion_y:
            correr = True
        while correr:
            self.mover(posicion_x, posicion_y)
            time.sleep(10/1000)
            if posicion_x == self.x and posicion_y == self.y:
                correr = False


class Juego(QObject):
    senal_empezar = pyqtSignal()
    senal_mover_icono = pyqtSignal(int, int, int)

    senal_aparecer_icono = pyqtSignal(int, int, int, int)

    def __init__(self, ancho, largo, tamaño):
        super().__init__()
        self.ancho = ancho
        self.largo = largo
        self.tamaño = tamaño

        self.todos = {}

    def empezar(self):
        self.crear_icono()
        self.senal_empezar.emit()

    def crear_icono(self):
        x = randint(0, 500-self.tamaño)
        y = randint(0, 500-self.tamaño)
        tamaño = self.tamaño
        velocidad = 3
        icono = Icono(x, y, tamaño, velocidad, self.senal_mover_icono)
        self.todos[icono.id] = icono
        self.senal_aparecer_icono.emit(icono.id, x, y, tamaño)

    def mover_icono(self, id_icono):
        icono = self.todos[id_icono]
        icono.start()
