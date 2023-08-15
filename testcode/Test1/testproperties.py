# getters obtener el valor de un atributo privado
# setters actualizar el valor un atributo privado

class Auto:

    def __init__(self, marca, modelo, año, color, km):
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.color = color
        self._kilometraje = km  # Atributo privado
        self._ubicacion = (-33.45, -70.63)  # Atributo privado
        self.dueño = None

    # Metodo getter
    def get_kilometraje(self):
        return self._kilometraje

    # Metodo setter
    def set_kilometraje(self, kms):
        self._kilometraje = kms

    def conducir(self, kms):
        self._kilometraje += kms
        self._modificar_ubicacion()

    def vender(self, nuevo_dueño):
        self.dueño = nuevo_dueño

    def leer_odometro(self):
        return self._kilometraje

    def __modificar_ubicacion(self):
        print("Calcula nueva ubicación")
        self._ubicacion = (
            self._ubicacion[0] + 0.01, self._ubicacion[1] - 0.01)

# Deberíamos crear estos metodos ( getter y setter) para cada atributo privado

# Peroooo, existe el mecanismo properties que hace todo mas fácil


class Puente:

    def __init__(self, maximo):
        self.maximo = maximo
        self._personas = 0

    @property  # Se define una property de nombre personas, la cual se comporta como atributo cuyo metodo getter es método personas
    def personas(self):
        return self._personas

    @personas.setter  # y aparte usamos la property para definir el metodo stter correspondiente
    def personas(self, p):
        if p > self.maximo:
            self._personas = self.maximo
        elif p < 0:
            self._personas = 0
        else:
            self._personas = p

# Existe otro manera de definir propertys a parte de los decoradores


class Puente:

    def __init__(self, maximo):
        self.maximo = maximo
        self._personas = 0
    # Definirmos metodos pseudo-privados con _ antes del nombre del metodo

    def _get_personas(self):
        return self._personas

    def _set_personas(self, p):
        if p > self.maximo:
            self._personas = self.maximo
        elif p < 0:
            self._personas = 0
        else:
            self._personas = p

    personas = property(_get_personas, _set_personas)


class Puente:
    def __init__(self, maximo) -> None:
        self.maximo = maximo
        self._personas = 0

    @property
    def personas(self):
        return self._personas

    @personas.setter
    def personas(self, p):
        if p > self.maximo:
            self._personas = self.maximo
        elif p < 0:
            self._personas = 0
        else:
            self._personas = p


puente = Puente(15)
puente.personas += 7  # se puede utilizar solo .personas modificando personas mediante el metodo setter definido de la property correspondiente
print(f"Hay {puente.personas} personas en el puente.")
puente.personas += 2
print(f"Hay {puente.personas} personas en el puente.")
puente.personas += 5
print(f"Hay {puente.personas} personas en el puente.")
puente.personas -= 15
print(f"Hay {puente.personas} personas en el puente.")


print(puente.personas)
