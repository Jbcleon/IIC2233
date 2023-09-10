import sys
import typing
from PyQt6 import QtCore
from PyQt6.QtCore import QObject, pyqtSignal
from PyQt6.QtWidgets import QApplication, QPushButton, QLabel, QWidget, QVBoxLayout


class Contador(QWidget):
    clics = 0

    def __init__(self, *args, **kargs) -> None:
        super().__init__(*args, **kargs)
        self.inicializar()

    def inicializar(self):

        self.setGeometry(200, 100, 200, 200)
        '''Se crea la etiqueta'''
        self.etiqueta = QLabel('0 clics', self)
        self.etiqueta.resize(self.etiqueta.sizeHint())

        '''Se crea el botón que emitirá señal'''
        self.boton = QPushButton('Clic', self)
        self.boton.clicked.connect(self.boton_clickeado)

        vbox = QVBoxLayout()
        vbox.stretch(1)
        vbox.addWidget(self.etiqueta)
        vbox.addWidget(self.boton)
        vbox.stretch(1)
        self.setLayout(vbox)
        self.setWindowTitle('Cuenta cliscs')

    def boton_clickeado(self):
        self.clics += 1
        self.etiqueta.setText(f'{self.clics} clics')
        self.etiqueta.resize(self.etiqueta.sizeHint())


if __name__ == '__main__':
    app = QApplication([])
    contador = Contador()
    contador.show()
    sys.exit(app.exec())
