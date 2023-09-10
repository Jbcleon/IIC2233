import sys
import os
from random import randint
from PyQt6 import QtCore, QtGui
from PyQt6.QtCore import QObject, pyqtSignal
from PyQt6.QtWidgets import QWidget, QApplication, QLabel
from PyQt6.QtGui import QPixmap


class Follow(QWidget):
    def __init__(self, *args, **kargs) -> None:
        super().__init__(*args, **kargs)
        '''Se configura el nombre'''
        self.setWindowTitle('Random')
        '''Se configura una ventana de tamaño 500x500'''
        self.setGeometry(300, 300, 500, 500)
        '''Se crea una label que tendra QPixmap'''
        self.label = QLabel('', self)
        '''Se define la ruta de la imagen'''
        ruta = os.path.join('img', 'cuadro.png')
        '''Se crean los pixeles'''
        pixeles = QPixmap(ruta)
        '''Se agregan los pixeles a la label'''
        self.label.setPixmap(pixeles)

        '''se define una coordenada aleatoria para x'''
        x = randint(0, 450)
        y = randint(0, 450)

        '''Se define la posición de la label'''
        self.label.setGeometry(x, y, 50, 50)

        '''Se muestra la label'''
        self.label.show()

        '''Se define el atributo para comprobar si se hace click dentro de la label'''
        self.click_dentro_label = False

    def mousePressEvent(self, event) -> None:
        x = event.position().x()
        y = event.position().y()
        self.click_dentro_label = self.label.underMouse()
        if self.click_dentro_label:
            posx = randint(0, 450)
            posy = randint(0, 450)
            self.label.setGeometry(posx, posy, 50, 50)


if __name__ == '__main__':
    app = QApplication([])
    follow = Follow()
    follow.show()
    sys.exit(app.exec())
