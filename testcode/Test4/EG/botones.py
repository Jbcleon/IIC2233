import sys
import os
from PyQt6 import QtCore
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton
from PyQt6.QtGui import QPixmap

'''Para agregar botones a una ventana se debe importar de QtWidgets la función QPushButton'''


class MiVentana(QWidget):
    def __init__(self, *args, **kargs) -> None:
        super().__init__(*args, **kargs)
        self.init_gui()

    def init_gui(self):
        self.setGeometry(200, 100, 200, 300)
        self.setWindowTitle('Ola')

        '''Se puede agrupar conjunto de widgets en alguna estructura'''
        self.labels = {}
        self.labels['label1'] = QLabel('Texto:', self)
        self.labels['label1'].move(10, 15)
        self.labels['label2'] = QLabel('Aquí se escribe la respuestas:', self)
        self.labels['label2'].move(10, 50)

        '''Se creas un cuadro de texto'''
        self.edit1 = QLineEdit('', self)
        self.edit1.setGeometry(50, 15, 100, 20)

        '''Se crea el boton correspondiente'''
        self.boton1 = QPushButton('&Procesar', self)
        '''El uso del caracter & permite que la primera letra del mensaje esté destacada'''
        self.boton1.resize(self.boton1.sizeHint())
        '''El uso de sizeHint permite cambiar el tamñao a uno sugerido'''
        self.boton1.move(5, 70)

        '''Se muestra la ventana'''
        self.show()


if __name__ == '__main__':
    app = QApplication([])
    ventana = MiVentana()
    ventana.init_gui()
    sys.exit(app.exec())
