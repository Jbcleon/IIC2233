from PyQt6.QtWidgets import QApplication
from frontend.front import Ventana
import sys


from backend.back import Juego


class Simulacion:
    def __init__(self) -> None:
        self.frontend = Ventana()
        self.backend = Juego()

    def conectar(self):
        self.frontend.senal_empezar.connect(self.backend.empezar)
        self.frontend.senal_detener.connect(self.backend.detener)

        self.backend.senal_modificar_icono.connect(self.frontend.modificar)

    def iniciar(self):
        self.backend.crear_iconos()


if __name__ == "__main__":

    def hook(type_, value, traceback):
        print(type_)
        print(traceback)

    sys.__excepthook__ = hook

    app = QApplication([])
    simulacion = Simulacion()
    simulacion.iniciar()
    simulacion.conectar()

    sys.exit(app.exec())
