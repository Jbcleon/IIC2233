from abc import ABC, abstractmethod
from random import randint
from time import sleep
import random


class Personaje(ABC):

    def __init__(self, nombre, x, y, energia):
        self.nombre = nombre
        self.x = x
        self.y = y
        self.energia = energia

    @property
    def energia(self):
        return self.__energia

    @energia.setter
    def energia(self, valor):
        self.__energia = max(valor, 0)

    def simular(self):
        while self.energia > 0:
            sleep(1)
            self.saludar()
            self.moverse()
            self.gastar_energia()
        print("Perdí toda mi energía :(")

    @abstractmethod
    def moverse(self):
        pass

    @abstractmethod
    def gastar_energia(self):
        pass

    @abstractmethod
    def saludar(self):
        print(f"Soy {self.nombre}. Estoy en {(self.x, self.y)}.")


class Hechizero(Personaje):
    def __init__(self, nombre, x, y, energia, hechizo):
        super().__init__(nombre, x, y, energia)
        self.hechizo = hechizo

    def moverse(self):
        self.x += 1
        self.y = random.randint(-1, 1)

    def gastar_energia(self):
        self.energia -= 2

    def saludar(self):
        super().saludar()
        print(f'Te voy a {self.hechizo}')


Hechizero = Hechizero('Hechizero', 0, 0, 10, hechizo='Embrujar')
Hechizero.simular()
