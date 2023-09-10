import sys
import os
import typing
from PyQt6 import QtCore
from PyQt6.QtWidgets import QApplication, QPushButton, QLineEdit, QWidget, QLabel, QHBoxLayout, QVBoxLayout, QGridLayout, QRadioButton, QSpinBox, QCheckBox
from PyQt6.QtGui import QPixmap


class MiEspacio(QWidget):
    def __init__(self, *args, **kargs) -> None:
        super().__init__(*args, **kargs)
        self.init_gui()
        self.show()

    def init_gui(self):
        '''Se crea una layot horizontal que contenga una label y un EditLine'''
        labelnombre = QLabel('Usuario:', self)
        editusuario = QLineEdit('')
        hbox1 = QHBoxLayout()
        hbox1.addWidget(labelnombre)
        hbox1.addWidget(editusuario)

        '''Se crea una layout que contenga una label y una GridLayout de botones'''
        hbox2 = QHBoxLayout()

        gridlayoutbotones = QGridLayout()
        generos = ['Femenino', 'Masculino', 'No Binario', 'No Mencionar']
        for i in range(4):
            '''Se crean los QRadioButtons'''
            boton = QRadioButton(generos[i], self)
            gridlayoutbotones.addWidget(boton, i, 0)

        labelgenero = QLabel('Género:', self)

        hbox2.addWidget(labelgenero)
        hbox2.addLayout(gridlayoutbotones)

        '''Se crea una layout que contenga una label y un boton QSpinBox'''
        hbox3 = QHBoxLayout()
        labeledad = QLabel('Edad:', self)
        botonspin = QSpinBox(minimum=18, maximum=100, suffix=' años')

        hbox3.addWidget(labeledad)
        hbox3.addWidget(botonspin)

        '''Se crea una layout que contenga label Configuración y una QCheckbox'''
        hbox4 = QHBoxLayout()
        labelconfiguracion = QLabel('Configuración:', self)
        configuraciones = ['Cuenta privada',
                           'Recibir noticias', 'Aceptar términos y condiciones']
        '''Se crea un gridlayout que contendrá los checkbox'''
        checkboxs = QGridLayout()
        for i in range(3):
            '''Se crean los checkbox'''
            checkbox = QCheckBox(configuraciones[i], self)
            checkboxs.addWidget(checkbox, i, 0)

        hbox4.addWidget(labelconfiguracion)
        hbox4.addLayout(checkboxs)

        '''Se crea el boton continuar'''
        self.botoncontinuar = QPushButton('Continuar', self)
        self.botoncontinuar.resize(self.botoncontinuar.sizeHint())

        '''Se crea una layout vertical que contenga todos las layouts horizontales'''
        vbox = QVBoxLayout()
        vbox.addLayout(hbox1)
        vbox.addLayout(hbox2)
        vbox.addLayout(hbox3)
        vbox.addLayout(hbox4)
        vbox.addWidget(self.botoncontinuar)
        self.setLayout(vbox)
        self.setWindowTitle('Registro a MiEspacio')


if __name__ == '__main__':
    def hook(type, value, traceback):
        print(type)
        print(traceback)
    sys.__excepthook__ = hook

    app = QApplication([])
    ventana = MiEspacio()
    ventana.show()
    sys.exit(app.exec())
