from PyQt6.QtWidgets import QLabel
from PyQt6.QtGui import QPixmap, QMouseEvent
from PyQt6.QtCore import QPropertyAnimation, QPoint, Qt, pyqtSignal, QTimer
from parametros import (PATH_SPRITES, TIEMPO_MOVIMIENTO_ZANAHORIA,
                        TAMANO_CANON, TAMANO_ZANAHORIA, TIEMPO_BOMBA)
from os import path


class Canon(QLabel):
    senal_click = pyqtSignal()

    def __init__(self, parent, x: int, y: int, id: int, tipo: str) -> None:
        super().__init__(parent=parent)
        self.x = x
        self.y = y
        self.id = id
        self.tipo = tipo
        self.setGeometry(x, y, TAMANO_CANON, TAMANO_CANON)
        self.definir_sprite()

    def definir_sprite(self) -> None:
        '''Método encargado de definir la sprite según el tipo de canon'''
        if self.tipo == 'CU':
            sprite = 'canon_arriba.png'
        elif self.tipo == 'CD':
            sprite = 'canon_abajo.png'
        elif self.tipo == 'CL':
            sprite = 'canon_izquierda.png'
        elif self.tipo == 'CR':
            sprite = 'canon_derecha.png'
        path_sprite = path.join(*PATH_SPRITES, sprite)
        pixeles = QPixmap(path_sprite)
        self.setPixmap(pixeles.scaled(TAMANO_CANON, TAMANO_CANON))

    def mousePressEvent(self, evento: QMouseEvent) -> None:
        if evento.button() == Qt.MouseButton.LeftButton:
            self.senal_click.emit()


class Bomba(QLabel):
    senal_click = pyqtSignal()

    def __init__(self, parent, x: int, y: int, id: int, tipo: str) -> None:
        super().__init__(parent=parent)
        self.x = x
        self.y = y
        self.id = id
        self.tipo = tipo
        self.setGeometry(x, y, TAMANO_CANON, TAMANO_CANON)
        self.definir_sprite()

    def definir_sprite(self) -> None:
        '''Método encargado de definir la sprite según el tipo de bomba'''
        if self.tipo == 'BM':
            sprite = 'manzana_burbuja.png'
        elif self.tipo == 'BC':
            sprite = 'congelacion_burbuja.png'
        path_sprite = path.join(*PATH_SPRITES, sprite)
        pixeles = QPixmap(path_sprite)
        self.setPixmap(pixeles.scaled(TAMANO_CANON, TAMANO_CANON))

    def mousePressEvent(self, evento: QMouseEvent) -> None:
        if evento.button() == Qt.MouseButton.LeftButton:
            self.senal_click.emit()


class Zanahoria(QLabel):
    senal_click = pyqtSignal()

    def __init__(self, parent, x: int, y: int, id: int, tipo: str) -> None:
        super().__init__(parent=parent)
        self.x = x
        self.y = y
        self.id = id
        self.tipo = tipo
        self.setGeometry(x, y, TAMANO_ZANAHORIA, TAMANO_ZANAHORIA)
        self.definir_sprite()
        self.definir_sprite()

    def definir_sprite(self) -> None:
        '''Método encargado de definir la sprite según el tipo de zanahoria'''
        if self.tipo == 'ZU':
            sprite = 'zanahoria_arriba.png'
        elif self.tipo == 'ZD':
            sprite = 'zanahoria_abajo.png'
        elif self.tipo == 'ZL':
            sprite = 'zanahoria_izquierda.png'
        elif self.tipo == 'ZR':
            sprite = 'zanahoria_derecha.png'
        path_sprite = path.join(*PATH_SPRITES, sprite)
        self.sprite_principal = QPixmap(path_sprite)
        self.setPixmap(self.sprite_principal.scaled(
            TAMANO_CANON, TAMANO_CANON))

    def mover(self, posicion, key) -> None:
        '''Método encargado de mover la zanahoria a la posicion dada'''
        self.movimiento = True
        self.property_animacion = QPropertyAnimation(self, b'pos')
        self.property_animacion.finished.connect(self.animacion_terminada)
        self.property_animacion.setDuration(TIEMPO_MOVIMIENTO_ZANAHORIA)
        self.property_animacion.setStartValue(QPoint(self.x, self.y))
        self.property_animacion.setEndValue(QPoint(*posicion))
        self.x, self.y = posicion
        self.property_animacion.start()

    def animacion_terminada(self) -> None:
        '''Método encargado de cambiar estado al finalizar movimiento'''
        self.movimiento = False

    def mousePressEvent(self, evento: QMouseEvent) -> None:
        if evento.button() == Qt.MouseButton.LeftButton:
            self.senal_click.emit()


class Explosion(QLabel):
    def __init__(self, parent, x: int, y: int, tipo: str, id_elemento: int) -> None:
        super().__init__(parent=parent)
        self.x = x
        self.y = y
        self.tipo = tipo
        self.id = id_elemento
        self.setGeometry(x, y, TAMANO_CANON, TAMANO_CANON)
        self.definir_sprite()
        self.crear_timer()

    def definir_sprite(self) -> None:
        '''Método encargado de definir la sprite según el tipo de bomba'''
        if self.tipo == 'BM':
            sprite = 'explosion.png'
        elif self.tipo == 'BC':
            sprite = 'congelacion.png'
        path_sprite = path.join(*PATH_SPRITES, sprite)
        pixeles = QPixmap(path_sprite)
        self.setPixmap(pixeles.scaled(TAMANO_CANON, TAMANO_CANON))

    def crear_timer(self):
        self.timer = QTimer(self)
        self.timer.setSingleShot(True)
        self.timer.setInterval(1000*TIEMPO_BOMBA)
        self.timer.timeout.connect(self.ocultar)
        self.timer.start()

    def ocultar(self):
        self.hide()
