from PyQt6.QtWidgets import QApplication
from frontend.front import Ventana
from backend.back import Juego
import sys


class Simulacion:
    def __init__(self):
        # Instanciamos nuestros objeto Ventana y Juego
        self.frontend = Ventana()
        self.backend = Juego(500, 500, 50)

    # Conectamos señales
    def conectar(self):
        # Frontend notifica al backend cuando queremos detener un cuadrado
        self.frontend.senal_mov_icono.connect(self.backend.mover_icono)

        # Backend notifica al frontend cuando empieza todo, aparece un ícono
        # y se mueve un ícono
        self.backend.senal_empezar.connect(self.frontend.empezar)
        self.backend.senal_aparecer_icono.connect(self.frontend.aparecer_icono)
        self.backend.senal_mover_icono.connect(self.frontend.mover_icono)

    # Empezamos todo. En este caso es el backend quien comienza la ejecución de todo
    def iniciar(self):
        self.backend.empezar()


if __name__ == "__main__":

    def hook(type_, value, traceback):
        print(type_)
        print(traceback)

    sys.__excepthook__ = hook

    app = QApplication([])
    simulacion = Simulacion()
    simulacion.conectar()
    simulacion.iniciar()

    sys.exit(app.exec())
