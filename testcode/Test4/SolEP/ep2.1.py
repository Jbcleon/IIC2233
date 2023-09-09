
import sys
from PyQt6.QtWidgets import QWidget, QApplication


class MiVentana(QWidget):
    def __init__(self, posicion: tuple, dimensiones: tuple, *args, **kargs):
        super().__init__(*args, **kargs)
        self.setGeometry(*posicion, *dimensiones)
        self.setWindowTitle('Mi Primera Ventana')


if __name__ == '__main__':
    def hook(type, value, traceback):
        print(type)
        print(traceback)
    sys.__excepthook__ = hook

    app = QApplication([])
    ventana = MiVentana((50, 200), (1000, 1000))
    ventana.show()
    sys.exit(app.exec())
