import sys
import os
from PyQt6 import QtCore
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QLineEdit
from PyQt6.QtGui import QPixmap

'''Para agregar imagenes a una ventana se utiliza QPixmap'''


class MiVentana(QWidget):
    def __init__(self, *args, **kargs) -> None:
        super().__init__(*args, **kargs)
        self.init_gui()

    def init_gui(self):
        self.setGeometry(200, 100, 200, 200)
        self.setWindowTitle('Ola')

        '''Se crea el QLabel que contendrá la imagen'''

        self.labelimagen = QLabel(self)
        self.labelimagen.setGeometry(50, 50, 100, 100)

        '''Se define la ruta en la que esta la imagen'''
        ruta = os.path.join('img', 'python.jpg')

        '''Se crea la imagen como pixeles'''
        pixeles = QPixmap(ruta)

        '''Se agregan los pixeles a la label creada para contener la imagen'''

        self.labelimagen.setPixmap(pixeles)

        '''Se ajusta el tamaño de contenido al tamañodel elemento'''
        self.labelimagen.setScaledContents(True)

        '''Se muestra la ventana creada'''
        self.show()


'''En conclusión notamos que se debe crear una label para que contenga la imagen que queremos agregar. Y para agregar la imagen al label creado primero

    debemos crearla como pixeles utilizando la función QPixmap de QtGui'''
if __name__ == '__main__':
    app = QApplication([])
    ventana = MiVentana()
    ventana.init_gui()
    sys.exit(app.exec())
