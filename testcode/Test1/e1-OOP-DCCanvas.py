class Alumno:

    def __init__(self, nombre, apellido, numero_alumno):
        self.nombre = nombre
        self.apellido = apellido
        self.numero_alumno = numero_alumno
        self.clases_asistidas = []


class Sala:

    def __init__(self, lista_alumnos, numero_sala, sigla):
        self.lista_alumnos = lista_alumnos
        self.numero_sala = numero_sala
        self.sigla = sigla

    def ingresar_alumno(self, alumno):
        if (alumno.nombre, str(alumno.numero_alumno)) in self.lista_alumnos:
            alumno.clases_asistidas.append(self.sigla)
            print(
                f'{alumno.nombre} {alumno.apellido} ha ingresado a la Sala {self.numero_sala} - {self.sigla}')
        else:
            print(
                f'{alumno.nombre} {alumno.apellido} se ha intentado colar a la Sala {self.numero_sala} - {self.sigla}')


if __name__ == "__main__":
    javier = Alumno("Javier", "Gomez", "18639942")
    josefa = Alumno("Josefa", "Paz", "16645578")
    tomas = Alumno("Tomas", "Gonzalez", "19638225")

    sala = Sala([("Michael", "19643721"), ("Silvana", "18632890"), ("Tomas", "19638225"),
                 ("Josefa", "16645578"), ("Javier", "16665798"), ("", "")], 666, "IIC2233")
    sala.ingresar_alumno(javier)
    sala.ingresar_alumno(josefa)
    sala.ingresar_alumno(tomas)
