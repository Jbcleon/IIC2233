class Carro:

    def __init__(self, pan, leche, agua):
        self.pan = pan
        self.leche = leche
        self.agua = agua

    def __add__(self, otro):

        suma_pan = self.pan + otro.pan
        suma_leche = self.leche + otro.leche
        suma_agua = self.agua + otro.agua

        return Carro(suma_pan, suma_leche, suma_agua)

    def __str__(self):
        return f"Pan:{self.pan}, Leche:{self.leche}, Agua:{self.agua}"

    def saludar(self):
        print("Hola")


carro_1 = Carro(1, 2, 3)
carro_2 = Carro(3, 4, 5)
carro_sumado = carro_1 + carro_2
print(carro_sumado)
