import sys
import typing
from PyQt6 import QtCore
from PyQt6.QtWidgets import QWidget, QApplication


'''Al definir self.setGeometry(x,y,ancho,alto) definimos el x y el y como el origen, el cual por defecto está en la esquina superior izquierda'''

'''Si creamos una ventana nuevamente podemos ir probando con los valores'''


class MiVentana(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setGeometry(600, 400, 500, 500)
        self.setWindowTitle('ola')


if __name__ == '__main__':
    app = QApplication([])
    ventana = MiVentana()
    ventana.show()
    sys.exit(app.exec())
