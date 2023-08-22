from abc import ABC, abstractmethod
# Completar


class EstudianteUc(ABC):
    # Clase base

    def __init__(self, nombre, numero_estudiante, semestre_actual):
        self.nombre = nombre
        self.numero_estudiante = numero_estudiante
        self.semestre_actual = semestre_actual

    def asistir_clase(self, clase):
        print(f"Asistiendo a la clase de {clase}")

    def procrastinar(self):
        print("Zzzzzz...")

    @abstractmethod
    def ir_a_la_universidad(self):
        pass

    @abstractmethod
    def pasar_de_largo(self):
        pass

# Completar


class EstudianteDCC(EstudianteUc):
    # Heredamos de EstudianteUC

    def __init__(self, sist_operativo, version_python, nombre, numero_estudiante, semestre_actual, *args, **kwargs):
        # Completar
        # Heredamos los atributos necesarios (lo mismo para las otras clases que heredan)
        super().__init__(self, nombre, numero_estudiante, semestre_actual, *args, **kwargs)
        self.sist_operativo = sist_operativo
        self.version_python = version_python

    def programar(self):
        print(f"Programando en python versión {self.version_python}")

    def pasar_de_largo(self):
        print("No entiendo la multiherencia...")

    def ir_a_la_universidad(self):
        print("Yendo al DCC...")
# Completar


class SeleccionadoUC(EstudianteUc):

    def __init__(self, seleccion, *args, **kwargs):
        # Completar
        self.seleccion = seleccion

    def juego(self, contrincante):
        print(f"Jugando contra {contrincante}")

    def ir_a_la_universidad(self):
        print("Yendo a las canchas de deporte")
# Completar


class SeleccionadoDCC:
    # Hacemos multiherencia

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def seleccionado(self):
        print(
            f"Llegue al top, estoy compitiendo profesionalmente en la seleccion {self.seleccion}!")


Juan = SeleccionadoDCC(nombre="Juan", numero_estudiante=1232,
                       semestre_actual=2, sist_operativo="python",
                       version_python=3.10, seleccion="Chilena")
Juan.seleccionado()
