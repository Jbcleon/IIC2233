# ventana_ejercicio_1.py
import sys
from PyQt6.QtCore import pyqtSignal, QObject
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton, QLineEdit, QHBoxLayout, QVBoxLayout)
from calculadora import Calculadora


class Ventana(QWidget):
    senal_calcular = pyqtSignal(dict)
    accion = {'valor1': '', 'valor2': '', 'operacion': ''}

    def __init__(self, *args, **kargs):
        super().__init__(*args, **kargs)
        '''Se crea la label de valor 1 y valor 2'''
        self.label1 = QLabel('Valor 1:', self)
        self.label2 = QLabel('Valor 2:', self)

        '''Se crean los LineEdit'''
        self.edit1 = QLineEdit(self)
        self.edit2 = QLineEdit(self)

        '''Se crean 4 botonoes en HLayout y se conectan a la función boton_clickeado para que envie señales'''
        self.botonsuma = QPushButton('+', self)
        self.botonsuma.clicked.connect(self.boton_clickeado)
        self.botonresta = QPushButton('-', self)
        self.botonresta.clicked.connect(self.boton_clickeado)
        self.botonmultiplicacion = QPushButton('X', self)
        self.botonmultiplicacion.clicked.connect(self.boton_clickeado)
        self.botondivision = QPushButton(':', self)
        self.botondivision.clicked.connect(self.boton_clickeado)

        hboxbotones = QHBoxLayout()
        '''Se agregan los botones'''
        hboxbotones.addWidget(self.botonsuma)
        hboxbotones.addWidget(self.botonresta)
        hboxbotones.addWidget(self.botonmultiplicacion)
        hboxbotones.addWidget(self.botondivision)

        '''Se crea una label que tendrá el resultado'''
        self.resultado = QLabel('Resultado:', self)
        '''Se cre una Vlayout que contendrá todos los elementos'''
        vbox = QVBoxLayout()
        vbox.stretch(1)
        vbox.addWidget(self.label1)
        vbox.addWidget(self.edit1)
        vbox.addWidget(self.label2)
        vbox.addWidget(self.edit2)
        vbox.addLayout(hboxbotones)
        vbox.addWidget(self.resultado)

        self.setLayout(vbox)

    def boton_clickeado(self):
        sender = self.sender()
        valor1 = self.edit1.text()
        valor2 = self.edit2.text()
        self.accion['valor1'] = valor1
        self.accion['valor2'] = valor2
        if sender.text() == '+':
            self.accion['operacion'] = 'sumar'
        elif sender.text() == '-':
            self.accion['operacion'] = 'restar'
        elif sender.text() == 'X':
            self.accion['operacion'] = 'multiplicar'
        elif sender.text() == ':':
            self.accion['operacion'] = 'dividir'
        self.senal_calcular.emit(self.accion)

    def actualizar_resultado(self, texto):
        self.resultado.setText(f'Resultado: {texto}')
        self.resultado.resize(self.resultado.sizeHint())
        self.resultado.repaint()


if __name__ == '__main__':
    def hook(type, value, traceback):
        print(type)
        print(traceback)

    sys.__excepthook__ = hook

    app = QApplication([])
    calculadora = Calculadora()
    ventana = Ventana()
    ventana.show()

    # conectar señales a continuación
    # Recuerda conectar cada señal con el método de la clase que corresponda
    calculadora.senal_mostrar_resultado.connect(ventana.actualizar_resultado)
    ventana.senal_calcular.connect(calculadora.validar_input)

    sys.exit(app.exec())
