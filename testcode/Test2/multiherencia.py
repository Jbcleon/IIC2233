# Versión 3 - No usar super en cada Maestro, pero que Avatar llame al método de cada maestro.

class MaestroFuego:
    def __init__(self, nombre: str):
        self.nombre = nombre

    def saludar(self):
        print(f"Hola!! mi nombre es {self.nombre} y soy un maestro fuego")

    def fuego_control(self):
        print("¡Fuego control!")


class MaestroAgua:
    def __init__(self, nombre: str):
        self.nombre = nombre

    def saludar(self):
        print(f"Hola!! mi nombre es {self.nombre} y soy un maestro agua")

    def agua_control(self):
        print("¡Agua control!")


class MaestroTierra:
    def __init__(self, nombre: str):
        self.nombre = nombre

    def saludar(self):
        print(f"Hola!! mi nombre es {self.nombre} y soy un maestro tierra")

    def tierra_control(self):
        print("¡Tierra control!")


class MaestroAire:
    def __init__(self, nombre: str):
        self.nombre = nombre

    def saludar(self):
        print(f"Hola!! mi nombre es {self.nombre} y soy un maestro aire")

    def aire_control(self):
        print("¡Aire control!")


class Avatar(MaestroFuego, MaestroAgua, MaestroTierra, MaestroAire):
    def __init__(self, nombre: str):
        super().__init__(nombre)

    def saludar(self):
        MaestroFuego.saludar(self)
        MaestroAgua.saludar(self)
        MaestroTierra.saludar(self)
        MaestroAire.saludar(self)
