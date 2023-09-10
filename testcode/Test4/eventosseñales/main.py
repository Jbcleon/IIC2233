
import sys
import typing
from PyQt6 import QtCore
from PyQt6.QtWidgets import (QApplication, QWidget, QPushButton, QLabel,
                             QGridLayout, QVBoxLayout)


class MiVentana(QWidget):
    def __init__(self, *args, **kargs) -> None:
        super().__init__(*args, **kargs)
        self.init_gui()

    def init_gui(self):
        self.label1 = QLabel('Status:', self)
        self.grilla = QGridLayout()
        valores = ['1', '2', '3',
                   '4', '5', '6',
                   '7', '8', '9',
                   '0', 'CE', 'C']
        posiciones = [(i, j) for i in range(4) for j in range(3)]
        for posicion, valor in zip(posiciones, valores):
            boton = QPushButton(valor, self)
            '''Ahora se conecta el evento clicked( de cada boton con el slot correspondiente. En este ejemplo todos los botones utilizan el mismo slot )'''
            boton.clicked.connect(self.boton_clickeado)
            self.grilla.addWidget(boton, *posicion)

        vbox = QVBoxLayout()
        vbox.addWidget(self.label1)
        vbox.addLayout(self.grilla)
        self.setLayout(vbox)

        self.move(300, 150)
        self.setWindowTitle('Calculator')

    '''Se define la fucnión botón cllickeado'''

    def boton_clickeado(self):
        '''Sender retorna el objeto que fue clickeado'''
        boton = self.sender()

        '''Se obtiene el identificador en la grilla'''
        identificador = self.grilla.indexOf(boton)
        posicion = self.grilla.getItemPosition(identificador)

        '''Se actualiza el label'''
        self.label1.setText(
            f'Status: Presionado boton {identificador}, en fila/columna: {posicion[:2]}.')


if __name__ == '__main__':
    def hook(type, value, traceback):
        print(type)
        print(traceback)

    sys.__excepthook__ = hook
    app = QApplication([])
    form = MiVentana()
    form.show()
    sys.exit(app.exec())
