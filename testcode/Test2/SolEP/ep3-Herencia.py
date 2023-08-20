from random import randint


class Tarea:
    def __init__(self, nombre, lenguaje):
        self.nombre = nombre
        self.lenguaje = lenguaje


class Tutor:
    def __init__(self, edad, universidad, lenguaje_favorito, hobby):
        self.edad = edad
        self.universidad = universidad
        self.lenguaje_favorito = lenguaje_favorito
        self.hobby = hobby

    def presentarse(self):
        print(f'Mi edad es {self.edad} años, estudié en {self.universidad}, mi lenguaje favorito es {self.lenguaje_favorito} y mi hobby es {self.hobby}')


class TutorProgramador(Tutor):
    def __init__(self, edad, universidad, lenguaje_favorito, hobby):
        super().__init__(edad, universidad, lenguaje_favorito, hobby)

    def programar_tarea(self, nombre):
        tarea = Tarea(nombre, self.lenguaje_favorito)
        return tarea


class TutorCorrector(Tutor):
    def __init__(self, edad, universidad, lenguaje_favorito, hobby):
        super().__init__(edad, universidad, lenguaje_favorito, hobby)

    def corregir_tarea(self, tarea):
        if tarea.lenguaje == self.lenguaje_favorito:
            return randint(1, 7)
        else:
            return 'No Corregido'


class TutorDocente(Tutor):
    def __init__(self, edad, universidad, lenguaje_favorito, hobby):
        super().__init__(edad, universidad, lenguaje_favorito, hobby)

    def aviso_profesor(self, valor):
        if valor == 'No Corregido':
            return 'Tarea no corregida por el ayudante'
        elif valor > 4:
            return 'Muy bien'
        elif valor >= 1 or valor <= 4:
            return 'debes mejorar'


if __name__ == "__main__":
    pedro = TutorDocente(
        "18", "Pontificia Universidad Católi", "java", "tenis")
    andrea = TutorProgramador("20", "Universidad de Chi", "python", "pintar")
    juan = TutorProgramador("19", "Universidad Santa María", "C#", "leer")
    paola = TutorCorrector("22", "Universidad de Chi", "python", "programar")
    tarea1 = andrea.programar_tarea("Tarea 1")
    tarea2 = juan.programar_tarea("Tarea 2")
    resultado1 = paola.corregir_tarea(tarea1)
    resultado2 = paola.corregir_tarea(tarea2)
    print(f'Soy Pedro y sus resultados son:')
    print(pedro.aviso_profesor(resultado1))
    print(pedro.aviso_profesor(resultado2))
