import typing
from PyQt6 import QtCore, QtGui
from PyQt6.QtWidgets import QLabel, QWidget
from PyQt6.QtGui import QPixmap, QColor
from PyQt6.QtCore import pyqtSignal, Qt


class IconoClickeable(QLabel):
    # Señal que avisa que el QLabel fue seleccionado por el click
    # derecho del mouse. Envía el ID del QLabel
    senal_click = pyqtSignal(int)

    def __init__(self, parent, id):
        super().__init__(parent=parent)
        self.id = id

    # Hacemos overriding de mousePressEvent para detectar cuando
    # presionamos este QLabel
    def mousePressEvent(self, evento):
        # Si el click es el mouse derecho, emito la señal
        if evento.button() == Qt.MouseButton.LeftButton:
            self.senal_click.emit(self.id)


class Ventana(QWidget):
    # Señal para avisar al backend que debe detener el movimiento de un rectangulo
    senal_mov_icono = pyqtSignal(int)

    def __init__(self):
        super().__init__()

        self.ancho = 500
        self.largo = 500

        # Definimos tamaño y título de la ventana
        self.setGeometry(100, 100, self.ancho, self.largo)
        self.setWindowTitle("Sigue el cuadrado")

        # Definimos QLabel para el fondo de la ventana
        self.background = QLabel(self)
        self.background.setStyleSheet("background: gray;")
        self.background.setGeometry(0, 0, self.ancho, self.largo)

        # Diccionario para guardar cada labels
        self.labels = {}

    # Método encargado de hacer "show" del label y la ventana
    def empezar(self):
        self.background.show()
        self.show()

    # Método encargado de crear un QLabel
    def aparecer_icono(self, id_icono, x, y, tamaño):
        # Creamos nuestro label (IconoClickeable) y definimos su posición y tamaño
        label = IconoClickeable(self, id_icono)
        label.setGeometry(x, y, tamaño, tamaño)
        # Luego guardamos el label en nuestro diccionario
        self.labels[id_icono] = label

        # Conectamos su señal con nuestro método "parar_icono"
        label.senal_click.connect(self.mov_icono)

        # Creamos un QPimaxo
        pixmap = QPixmap(tamaño, tamaño)
        # Pintamos el QPixmap
        pixmap.fill(QColor(0, 102, 255))
        # Le damos el QPixmap al label
        label.setPixmap(pixmap)

        # Mostramos el label
        label.show()

    # Método encargado de mover un QLabel
    def mover_icono(self, id_icono, x, y):
        # Buscamos el label a mover
        label = self.labels[id_icono]

        # Movemos el label
        label.move(x, y)

    # Método encargado de parar un QLabel
    def mov_icono(self, id_icono):

        # Avisamos al backend que detenga su movimiento
        self.senal_mov_icono.emit(id_icono)
