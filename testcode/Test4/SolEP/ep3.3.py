import sys
import os
from PyQt6.QtWidgets import (QApplication, QWidget, QLabel, QVBoxLayout)
from PyQt6.QtGui import (QPixmap, QColor)
from PyQt6.QtCore import Qt


class MiVentana(QWidget):
    def __init__(self):
        super().__init__()
        self.inicializa_gui()

    def inicializa_gui(self):
        self.setGeometry(200, 200, 300, 300)
        '''Se crea una label que contenga el color inicialmente blanco'''
        self.label = QLabel('Blanco', self)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        '''Se crea una label que contenga el color en Pixmap'''
        self.labelcolor = QLabel(self)
        '''Se crea un QPixMap'''
        self.colorimagen = QPixmap(100, 100)
        self.colorimagen.fill(Qt.GlobalColor.white)
        self.labelcolor.setPixmap(self.colorimagen)
        self.labelcolor.setAlignment(Qt.AlignmentFlag.AlignCenter)

        vbox = QVBoxLayout()
        vbox.stretch(1)
        vbox.addWidget(self.label)
        vbox.stretch(1)
        vbox.addWidget(self.labelcolor)
        self.setLayout(vbox)
        vbox.stretch(1)

    def keyPressEvent(self, event):
        '''Verde'''
        if event.key() == 86:
            self.label.setText('Verde')
            self.label.resize(self.label.sizeHint())
            self.colorimagen.fill(Qt.GlobalColor.green)
            self.labelcolor.setPixmap(self.colorimagen)

        '''Rojo'''
        if event.key() == 82:
            self.label.setText('Rojo')
            self.label.resize(self.label.sizeHint())
            self.colorimagen.fill(Qt.GlobalColor.red)
            self.labelcolor.setPixmap(self.colorimagen)

        '''Azul'''
        if event.key() == 65:
            self.label.setText('Azul')
            self.label.resize(self.label.sizeHint())
            self.colorimagen.fill(Qt.GlobalColor.blue)
            self.labelcolor.setPixmap(self.colorimagen)

        '''Blanco'''
        if event.key() == 66:
            self.label.setText('Blanco')
            self.label.resize(self.label.sizeHint())
            self.colorimagen.fill(Qt.GlobalColor.white)
            self.labelcolor.setPixmap(self.colorimagen)


if __name__ == '__main__':
    def hook(type, value, traceback):
        print(type)
        print(traceback)
    sys.__excepthook__ = hook

    app = QApplication([])
    ex = MiVentana()
    ex.show()
    sys.exit(app.exec())
