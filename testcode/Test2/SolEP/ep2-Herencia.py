from random import randint
from os import path


class Musico:
    def __init__(self, nombre, afinidad):
        self.nombre = nombre
        self.afinidad = afinidad

    def presentarse(self):
        print(
            f'¡Hola! Mi nombre es {self.nombre} y soy {type(self).__name__}.')


# Completar y modificar si es necesario
class Cantante(Musico):
    def __init__(self, nombre, afinidad, tono):
        super().__init__(nombre, afinidad)
        self.tono = tono

    def cantar(self):
        if self.tono == 'Bajo':
            return self.afinidad*2
        elif self.tono == 'Soprano':
            return (self.afinidad * (1/2))
        elif self.tono == 'Tenor':
            return self.afinidad


class Guitarrista(Musico):
    def __init__(self, nombre, afinidad, tipo_guitarra):
        super().__init__(nombre, afinidad)
        self.tipo_guitarra = tipo_guitarra

    def guitarrear(self):
        if self.tipo_guitarra == 'Acústica':
            return self.afinidad+25
        elif self.tipo_guitarra == 'Eléctrica':
            return self.afinidad-14


class Baterista(Musico):
    def __init__(self, nombre, afinidad, ritmo_preferido):
        super().__init__(nombre, afinidad)
        self.ritmo_preferido = ritmo_preferido

    def percutir(self):
        return randint(1, self.afinidad) + self.ritmo_preferido/2


cantantes = []
guitarristas = []
bateristas = []
with open(path.join("data", "musicians.csv")) as archivo:
    archivo.readline()
    for linea in archivo:
        nombre, afinidad, especialidad, detalle = linea.strip().split(",")
        if especialidad == "Cantante":
            cantantes.append(Cantante(nombre, int(afinidad), detalle))
        elif especialidad == "Guitarrista":
            guitarristas.append(Guitarrista(nombre, int(afinidad), detalle))
        else:
            bateristas.append(Baterista(nombre, int(afinidad), int(detalle)))
for musico in cantantes + guitarristas + bateristas:
    musico.presentarse()
    if type(musico) == Cantante:
        print(f"{musico.nombre} obtuvo {musico.cantar()} de afinidad final.")
    elif type(musico) == Guitarrista:
        print(f"{musico.nombre} obtuvo {musico.guitarrear()} de afinidad final.")
    else:
        print(f"{musico.nombre} obtuvo {musico.percutir()} de afinidad final.")
