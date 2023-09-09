import sys
import typing
from PyQt6 import QtCore
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QLineEdit, QHBoxLayout, QVBoxLayout

'''Permiten manejar de forma más simple y práctica la distribucón de widgets en una ventana'''
'''Existe QHBoxLayout y QVBox Layou que permiten alinear los widgets'''


class MiVentana(QWidget):
    def __init__(self, *args, **kargs) -> None:
        super().__init__(*args, **kargs)
        self.init_gui()

    def init_gui(self):
        '''Se define el tamaño de la ventana'''
        self.setGeometry(100, 100, 300, 300)
        self.label1 = QLabel('Texto1:', self)
        self.edit1 = QLineEdit('', self)
        self.edit1.resize(100, 20)
        self.boton1 = QPushButton('&Calcular', self)
        self.boton1.resize(self.boton1.sizeHint())

        '''Se crea un layout horizonntal'''

        hbox = QHBoxLayout()
        hbox.addStretch(1)
        hbox.addWidget(self.label1)
        hbox.addWidget(self.edit1)
        hbox.addWidget(self.boton1)
        hbox.addStretch(1)

        '''Se crea un layout vertical y se agrega el horizontal'''

        vbox = QVBoxLayout()
        vbox.addStretch(5)  # cuadro vacio
        vbox.addLayout(hbox)
        vbox.addStretch(1)
        self.setLayout(vbox)

        self.show()


if __name__ == '__main__':
    app = QApplication([])
    ventana = MiVentana()
    ventana.init_gui()
    sys.exit(app.exec())
