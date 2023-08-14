# Definir una clase auto


class Auto:
    def __init__(self, marca, modelo, año, color, km) -> None:
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.color = color
        self._kilometraje = km
        self._ubicacion = (-33.45, -70.63)
        self.dueño = None

    def conducir(self, kms):
        self._kilometraje += kms
        self.__modificar_ubicacion()

    def vender(self, nuevo_dueño):
        self.dueño = nuevo_dueño

    def leer_odometro(self):
        return self._kilometraje

    def __modificar_ubicacion(self):
        print("Calcula nueva ubicación")
        self.__ubicacion = (
            self._ubicacion[0] + 0.01, self._ubicacion[1] - 0.01)


# auto_1 = Auto("kia", "sportage", 2000, "blanco", 145230)
# auto_2 = Auto("suzuki", "grand nomade", 2015, "naranjo", 35695)
# auto_2.conducir(1450)
# auto_1.vender("Enrique")


# Definimos la clase Departamento

class Departamento:
    def __init__(self, _id, mts2, valor, num_dors, num_banos) -> None:
        self._id = _id  # Se utiliza _id ya que id es una keyword de python
        self.mts2 = mts2
        self.valor = valor
        self.num_dors = num_dors
        self.num_banos = num_banos
        self.vendido = False

    def vender(self):
        if not self.vendido:
            self.vendido = True
        else:
            print(f'Departamento {self._id} ya se vendió')


depto = Departamento(1, 100, 5000, 3, 2)
print(f"¿El departamento está vendido? {depto.vendido}")
depto.vender()
print(f"¿El departamento está vendido? {depto.vendido}")
depto.vender()
