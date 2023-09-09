import sys
from PyQt6 import QtCore
from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QLineEdit, QHBoxLayout, QVBoxLayout, QGridLayout

'''Permiten manejar de forma más simple y práctica la distribucón de widgets en una ventana'''
'''Este layout permite distribuir los widgets en una especie de grilla'''

'''Es como una matriz y para agregar elementos a este layoutb se utiliza addWidget(widget, i ,j)
    Siendo i la coordenada en x y j la coordenada en y
'''


class MiVentana(QWidget):
    def __init__(self, *args, **kargs) -> None:
        super().__init__(*args, **kargs)
        self.init_gui()
        self.show()

    def init_gui(self):
        '''Se crea un label para status'''
        self.label = QLabel('Status:', self)
        '''Se  crea la grilla que contendrá los widgets'''
        self.grilla = QGridLayout()

        '''Se crea la lista'''
        valores: list = ['1', '2', '3',
                         '4', '5', '6',
                         '7', '8', '9',
                         '0', 'CE', 'C']

        '''Se generan las posiciones de los botones en la grillas'''
        posiciones: list = [(i, j) for i in range(4) for j in range(3)]

        for posicion, valor in zip(posiciones, valores):
            boton = QPushButton(valor, self)
            self.grilla.addWidget(boton, *posicion)

        '''Se crea una layout vertical'''
        vbox = QVBoxLayout()
        vbox.addWidget(self.label)
        '''Se agrella la grilla'''

        vbox.addLayout(self.grilla)
        self.setLayout(vbox)
        self.setWindowTitle('Calculator')


if __name__ == '__main__':
    app = QApplication([])
    ventana = MiVentana()
    ventana.init_gui()
    sys.exit(app.exec())
