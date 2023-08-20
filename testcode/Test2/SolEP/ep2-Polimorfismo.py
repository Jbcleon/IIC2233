from os import path


class Progragotchi:
    def __init__(self, nombre, edad, peso, hambre):
        self.nombre = nombre
        self.edad = edad
        self.peso = peso
        self.hambre = hambre


class Puroguragotchi(Progragotchi):
    def __init__(self, nombre, edad, peso, hambre):
        super().__init__(nombre, edad, peso, hambre)

    def obtener_vida(self):
        vida = 100-self.peso*self.hambre
        if vida < 0:
            vida = 0
        return vida

    def __gt__(self, otro):
        return self.obtener_vida() > otro.obtener_vida()


class Tamaprogra(Progragotchi):
    def __init__(self, nombre, edad, peso, hambre):
        super().__init__(nombre, edad, peso, hambre)

    def obtener_vida(self):
        if self.edad < 50:
            vida = 100-self.edad*self.hambre
        elif self.edad >= 50:
            vida = 100 - 2 * self.edad / self.peso
        if vida < 0:
            vida = 0
        return vida

    def __gt__(self, otro):
        return self.obtener_vida() > otro.obtener_vida()


class DCGotchi(Progragotchi):
    def __init__(self, nombre, edad, peso, hambre):
        super().__init__(nombre, edad, peso, hambre)

    def obtener_vida(self):
        vida = 10 * self.peso - 4 * self.edad * self.hambre
        if vida < 0:
            vida = 0
        return vida

    def __gt__(self, otro):
        return self.obtener_vida() > otro.obtener_vida()


progragotchis = []
with open(path.join("data", "progragotchis.csv")) as archivo:
    archivo.readline()
    for linea in archivo:
        nombre, edad, peso, hambre, gen = linea.strip().split(",")
        if gen == "1":
            progragotchis.append(Puroguragotchi(
                nombre, int(edad), int(peso), int(hambre)))
        elif gen == "2":
            progragotchis.append(Tamaprogra(
                nombre, int(edad), int(peso), int(hambre)))
        else:
            progragotchis.append(
                DCGotchi(nombre, int(edad), int(peso), int(hambre)))
progragotchis.sort(reverse=True)

print("Los 10 progragotchis con más vida son:")
for i in range(10):
    print(
        f"{progragotchis[i].nombre}, con {int(progragotchis[i].obtener_vida())} de vida ")
