from abc import ABC, abstractmethod
from random import randint
from time import sleep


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


class Jugador(Personaje):

    def moverse(self):
        # El jugador se mueve en la misma dirección de forma constante
        self.x += 1
        self.y += 1

    def gastar_energia(self):
        # Pierde una cantidad aleatoria de energía
        cambio = randint(-1, 3)
        self.energia -= cambio
        if cambio < 0:  # Puede que gane energía de vez en cuando
            print("¡Gané energía!")

    def saludar(self):
        # Utiliza la definición de Personaje para saludar
        super().saludar()


class Enemigo(Personaje):

    def moverse(self):
        # Se mueven aleatoriamente por el mapa
        self.x += randint(-1, 1)
        self.y += randint(-1, 1)

    def gastar_energia(self):
        # Gastan energía a tasa constante
        self.energia -= 1

    def saludar(self):
        # Agrega un grito por sobre la implementación original
        print("¡Te atraparé!")
        super().saludar()
