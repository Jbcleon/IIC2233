import sys
import os
import typing
from PyQt6 import QtCore
from PyQt6.QtWidgets import QApplication, QPushButton, QLineEdit, QWidget, QLabel, QHBoxLayout, QVBoxLayout, QGridLayout
from PyQt6.QtGui import QPixmap


class MiEspacio(QWidget):
    def __init__(self, *args, **kargs) -> None:
        super().__init__(*args, **kargs)
        self.init_gui()
        self.show()

    def init_gui(self):
        '''Se define el tamaño de la ventana'''
        self.setGeometry(100, 100, 300, 300)
        self.labelimagen = QLabel(self)

        '''Se crea la imagen para regarla a la laypr vertical'''
        '''¨Primero se crea la ruta'''
        ruta = ruta = os.path.join('img', 'ig.png')
        '''Se crean los pixeles'''
        pixeles = QPixmap(ruta)

        '''Se crea una label que contenga la imagen'''
        self.labelimagen.setPixmap(pixeles)

        '''Se ajusta el tamaño de la imagen al contenido'''
        self.labelimagen.setScaledContents(True)

        '''Se crea una grilla que contendra Los label y LineEdit'''
        self.grilla = QGridLayout()
        elementos = ['Nombre:', 'Correo:', 'Contraseña:']
        for i in range(3):
            hbox = QHBoxLayout()
            label = QLabel(elementos[i], self)
            edit = QLineEdit('')
            hbox.addWidget(label)
            hbox.addWidget(edit)
            self.grilla.addLayout(hbox, i, 0)

        self.boton = QPushButton('&Ingresar', self)
        self.boton.resize(self.boton.sizeHint())

        hboximagen = QHBoxLayout()
        hboximagen.stretch(5)
        hboximagen.addWidget(self.labelimagen)
        hboximagen.stretch(5)
        '''Se crea una layout vertical'''
        vbox = QVBoxLayout()
        vbox.addStretch(1)
        vbox.stretch(5)
        vbox.addLayout(hboximagen)
        vbox.stretch(5)
        vbox.addLayout(self.grilla)
        vbox.addWidget(self.boton)
        vbox.stretch(1)

        self.setLayout(vbox)
        self.setWindowTitle('Inicio Sesión a MiEspacio')


if __name__ == '__main__':
    def hook(type, value, traceback):
        print(type)
        print(traceback)
    sys.__excepthook__ = hook

    app = QApplication([])
    ventana = MiEspacio()
    ventana.show()
    sys.exit(app.exec())
