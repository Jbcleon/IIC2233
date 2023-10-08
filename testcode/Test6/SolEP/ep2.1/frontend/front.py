import typing
from PyQt6 import QtCore
from PyQt6.QtWidgets import QLabel, QApplication, QWidget, QPushButton, QHBoxLayout, QVBoxLayout
from PyQt6.QtGui import QPixmap, QColor
from PyQt6.QtCore import pyqtSignal, Qt
import sys


class Ventana(QWidget):
    senal_empezar = pyqtSignal()
    senal_detener = pyqtSignal()

    def __init__(self):
        super().__init__()

        self.setGeometry(100, 100, 250, 250)
        self.setWindowTitle('Cuadrados cambiantes')

        self.boton1 = QPushButton('Iniciar', self)
        self.boton1.clicked.connect(self.empezar)
        self.boton2 = QPushButton('Detener', self)
        self.boton2.clicked.connect(self.detener)
        self.hbox_botones = QHBoxLayout()
        self.hbox_botones.addWidget(self.boton1)
        self.hbox_botones.addWidget(self.boton2)

        self.cuadrado1 = QLabel(self)
        self.cuadrado2 = QLabel(self)
        self.pixmap1 = QPixmap(50, 50)
        self.pixmap2 = QPixmap(50, 50)
        self.pixmap1.fill(QColor(0, 255, 0))
        self.pixmap2.fill(QColor(0, 255, 0))

        self.cuadrado1.setPixmap(self.pixmap1)
        self.cuadrado2.setPixmap(self.pixmap2)

        self.hbox_cuadrados = QHBoxLayout()
        self.hbox_cuadrados.addStretch(1)
        self.hbox_cuadrados.addWidget(self.cuadrado1)
        self.hbox_cuadrados.addStretch(1)
        self.hbox_cuadrados.addWidget(self.cuadrado2)
        self.hbox_cuadrados.addStretch(1)

        self.hbox_cuadrados.replaceWidget
        self.vbox = QVBoxLayout()
        self.vbox.addLayout(self.hbox_cuadrados)
        self.vbox.addLayout(self.hbox_botones)
        self.setLayout(self.vbox)
        self.show()

    def modificar(self, id_icono, tamaño):

        if id_icono == 0:
            self.pixmap1 = QPixmap(tamaño, tamaño)
            self.pixmap1.fill(QColor(0, 255, 0))
            self.cuadrado1.setPixmap(self.pixmap1)
            self.hbox_cuadrados.replaceWidget(self.cuadrado1, self.cuadrado1)
        elif id_icono == 1:
            self.pixmap2 = QPixmap(tamaño, tamaño)
            self.pixmap2.fill(QColor(0, 255, 0))
            self.cuadrado2.setPixmap(self.pixmap2)
            self.hbox_cuadrados.replaceWidget(self.cuadrado2, self.cuadrado2)

    def empezar(self):
        self.senal_empezar.emit()

    def detener(self):
        self.senal_detener.emit()


if __name__ == "__main__":

    def hook(type_, value, traceback):
        print(type_)
        print(traceback)

    sys.__excepthook__ = hook

    app = QApplication([])
    ventana = Ventana()

    sys.exit(app.exec())
