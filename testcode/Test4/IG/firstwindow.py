import sys
from PyQt6.QtWidgets import QWidget, QApplication


class MiVentana(QWidget):
    def __init__(self):
        super().__init__()
        '''Se define la geometría de la ventana'''
        self.setGeometry(200, 100, 300, 300)
        '''Se define un nombre de la ventana'''
        self.setWindowTitle('Mi primera Ventana')


# Codigo que muestra errores
if __name__ == '__main__':
    def hook(type, value, traceback):
        print(type)
        print(traceback)
    sys.__excepthook__ = hook

    app = QApplication([])
    ventana = MiVentana()
    ventana.show()
    ventana2 = MiVentana()
    ventana2.show()
    sys.exit(app.exec())
