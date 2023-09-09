import sys
import typing
from PyQt6 import QtCore
from PyQt6.QtWidgets import QLabel, QWidget, QApplication, QLineEdit

########################################################################################
'''Etiquetas y cuadros de texto
    Provienen de los widgets y pueden controlar la entrada y salida de información.
    
    Etiquetas -> QLabel
    Cuadros de texto -> QLineEdit
    
    
    La siguiente Ventana contiene estos elementos
'''


class MiVentana(QWidget):
    def __init__(self, *args, **kargs) -> None:
        '''Método que inicializa la ventana'''
        super().__init__(*args, **kargs)
        self.init_gui()

    def init_gui(self):
        '''Se ajusta la geometría y el título'''
        self.setGeometry(200, 100, 200, 300)
        self.setWindowTitle('Ventana')

        '''Se agrega etiquetas '''
        self.label1 = QLabel('Texto 1', self)
        self.label1.move(10, 15)

        self.label2 = QLabel('Etiqueta 2', self)
        self.label2.move(10, 50)

        '''Se agrega un cuadrod de texto'''
        self.edit = QLineEdit('', self)
        self.edit.setGeometry(45, 15, 100, 20)

        '''Se despliega en pantalla'''
        self.show()


if __name__ == '__main__':
    app = QApplication([])
    ventana = MiVentana()
    ventana.init_gui()
    sys.exit(app.exec())
