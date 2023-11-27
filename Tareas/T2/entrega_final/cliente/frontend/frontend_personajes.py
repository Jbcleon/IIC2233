from PyQt6.QtWidgets import QLabel
from PyQt6.QtGui import QPixmap, QMouseEvent
from parametros import (PATH_SPRITES,
                        SPRITES_CONEJO,
                        SPRITES_LOBO_HORIZONTAL,
                        SPRITES_LOBO_VERTICAL,
                        TAMANO_PERSONAJES,
                        TIEMPO_MOVIMIENTO_CONEJO,
                        TIEMPO_LOBO_1)
from os import path
from PyQt6.QtCore import QTimer, QPropertyAnimation, QPoint, Qt, pyqtSignal


class ConejoChico(QLabel):
    senal_click = pyqtSignal()

    def __init__(self, parent, x: int, y: int, id: int) -> None:
        super().__init__(parent=parent)
        self.x = x
        self.y = y
        self.id = id
        self.sprites_actual: list = []
        self.setGeometry(x, y, TAMANO_PERSONAJES, TAMANO_PERSONAJES)
        self.definir_sprite()
        self.definir_imagenes()
        self.crear_timer_animacion()
        self.movimiento: bool = False
        self.redefinir_sprite: bool = False

    def definir_sprite(self):
        '''Método encargado de definir la sprite inicial de DCCconejoChico'''
        path_sprite = path.join(*PATH_SPRITES, 'conejo.png')
        pixeles = QPixmap(path_sprite)
        self.pixmap_inicial = pixeles
        self.setPixmap(pixeles.scaled(TAMANO_PERSONAJES, TAMANO_PERSONAJES))

    def definir_imagenes(self) -> None:
        ''' Método encargado de crear un diccionario de listas de 
            sprites por cada movimiento de DCConejoChico'''
        self.sprites_movimiento = {}
        for movimiento in SPRITES_CONEJO:
            lista_sprites = []
            for sprite in SPRITES_CONEJO[movimiento]:
                path_sprite = path.join(*PATH_SPRITES, sprite)
                pixeles_sprite = QPixmap(path_sprite)
                lista_sprites.append(pixeles_sprite)
            self.sprites_movimiento[movimiento] = lista_sprites

    def crear_timer_animacion(self) -> None:
        ''' Método encargado de crear un timer encargado de 
            cambiar la sprite para simular la animación'''
        self.indice_sprite_actual = 0
        self.timer_animacion = QTimer(self)
        self.timer_animacion.setInterval(int(TIEMPO_MOVIMIENTO_CONEJO/3))
        self.timer_animacion.timeout.connect(self.actualizar_sprite)

    def mover(self, posicion, key) -> None:
        ''' Método encargado de realizar la animacion de movimiento,
            iniciar el timer correspondiente y setear las sprites 
            según dirección'''
        self.movimiento = True
        self.property_animacion = QPropertyAnimation(self, b'pos')
        self.property_animacion.finished.connect(self.animacion_terminada)
        self.property_animacion.setDuration(TIEMPO_MOVIMIENTO_CONEJO)
        self.property_animacion.setStartValue(QPoint(self.x, self.y))
        self.property_animacion.setEndValue(QPoint(*posicion))
        self.x, self.y = posicion
        if key == 'W':
            self.sprites_actual = self.sprites_movimiento['arriba']
        elif key == 'A':
            self.sprites_actual = self.sprites_movimiento['izquierda']
        elif key == 'S':
            self.sprites_actual = self.sprites_movimiento['abajo']
        elif key == 'D':
            self.sprites_actual = self.sprites_movimiento['derecha']
        self.timer_animacion.start()
        self.property_animacion.start()

    def actualizar_sprite(self) -> None:
        '''Método target del timer que cambia sprites'''
        indice_sprite = self.indice_sprite_actual % 3
        self.setPixmap(self.sprites_actual[indice_sprite].scaled(50, 50))
        self.indice_sprite_actual += 1

    def animacion_terminada(self) -> None:
        ''' Método encargado de stetear sprite principal y 
            condiciones al terminar un movimiento'''
        self.movimiento = False
        self.timer_animacion.stop()
        if self.redefinir_sprite:
            self.redefinir_sprite = False
            self.setPixmap(self.pixmap_inicial.scaled(50, 50))

    def en_movimiento(self) -> bool:
        '''Método encargado de retornar si ConejoChico esta en movimiento o no'''
        return self.movimiento

    def establecer_sprite_principal(self) -> None:
        ''' Método encargado de setear condición que se debe cambiar a sprite 
            principal al terminar el movimiento'''
        self.redefinir_sprite = True

    def mousePressEvent(self, evento: QMouseEvent) -> None:
        if evento.button() == Qt.MouseButton.LeftButton:
            self.senal_click.emit()


class LoboVertical(QLabel):
    senal_click = pyqtSignal()

    def __init__(self, parent, x: int, y: int, id: int) -> None:
        super().__init__(parent=parent)
        self.x = x
        self.y = y
        self.id = id
        self.setGeometry(x, y, TAMANO_PERSONAJES, TAMANO_PERSONAJES)
        self.tiempo_movimiento=TIEMPO_LOBO_1
        self.definir_sprite()
        self.definir_imagenes()
        self.crear_timer_animacion()

    def definir_sprite(self) -> None:
        '''Método encargado de definir sprite inicial de Lobo'''
        path_sprite = path.join(*PATH_SPRITES, 'lobo_vertical_abajo_1.png')
        pixeles = QPixmap(path_sprite)
        self.setPixmap(pixeles.scaled(TAMANO_PERSONAJES, TAMANO_PERSONAJES))

    def definir_imagenes(self) -> None:
        ''' Método encargado de crear un diccionario de listas 
            de sprites por cada movimiento de LoboVertical'''
        self.sprites_movimiento = {}
        for movimiento in SPRITES_LOBO_VERTICAL:
            lista_sprites = []
            for sprite in SPRITES_LOBO_VERTICAL[movimiento]:
                path_sprite = path.join(*PATH_SPRITES, sprite)
                pixeles_sprite = QPixmap(path_sprite)
                lista_sprites.append(pixeles_sprite)
            self.sprites_movimiento[movimiento] = lista_sprites

    def crear_timer_animacion(self) -> None:
        ''' Método encargado de crear un timer encargado de 
            cambiar la sprite para simular la animación'''
        self.indice_sprite_actual = 0
        self.timer_animacion = QTimer(self)
        self.timer_animacion.setInterval(int(self.tiempo_movimiento/3))
        self.timer_animacion.timeout.connect(self.actualizar_sprite)

    def mover(self, posicion, key) -> None:
        ''' Método encargado de realizar la animacion de movimiento,
            iniciar el timer correspondiente y setear las sprites 
            según dirección'''
        self.movimiento = True
        self.property_animacion = QPropertyAnimation(self, b'pos')
        self.property_animacion.finished.connect(self.animacion_terminada)
        self.property_animacion.setDuration(self.tiempo_movimiento)
        self.property_animacion.setStartValue(QPoint(self.x, self.y))
        self.property_animacion.setEndValue(QPoint(*posicion))
        self.x, self.y = posicion
        if key == 'W':
            self.sprites_actual = self.sprites_movimiento['arriba']
        elif key == 'S':
            self.sprites_actual = self.sprites_movimiento['abajo']
        self.timer_animacion.start()
        self.property_animacion.start()

    def actualizar_sprite(self) -> None:
        '''Método target del timer que cambia sprites'''
        indice_sprite = self.indice_sprite_actual % 3
        self.setPixmap(self.sprites_actual[indice_sprite].scaled(50, 50))
        self.indice_sprite_actual += 1

    def animacion_terminada(self) -> None:
        ''' Método encargado de stetear sprite principal y 
            condiciones al terminar un movimiento'''
        self.movimiento = False
        self.timer_animacion.stop()
    
    def cambiar_tiempo(self,velocidad:float)->None:
        self.velocidad=velocidad
        self.tiempo_movimiento = int((1/self.velocidad)*1000)
        self.timer_animacion.setInterval(int(self.tiempo_movimiento/3))
        self.property_animacion.setDuration(self.tiempo_movimiento)

    def mousePressEvent(self, evento: QMouseEvent) -> None:
        if evento.button() == Qt.MouseButton.LeftButton:
            self.senal_click.emit()


class LoboHorizontal(QLabel):
    senal_click = pyqtSignal()

    def __init__(self, parent, x: int, y: int, id: int) -> None:
        super().__init__(parent=parent)
        self.x = x
        self.y = y
        self.id = id
        self.setGeometry(x, y, TAMANO_PERSONAJES, TAMANO_PERSONAJES)
        self.tiempo_movimiento=TIEMPO_LOBO_1
        self.definir_sprite()
        self.definir_imagenes()
        self.crear_timer_animacion()

    def definir_sprite(self) -> None:
        '''Método encargado de definir sprite inicial de Lobo'''
        path_sprite = path.join(*PATH_SPRITES, 'lobo_horizontal_derecha_1.png')
        pixeles = QPixmap(path_sprite)
        self.setPixmap(pixeles.scaled(TAMANO_PERSONAJES, TAMANO_PERSONAJES))

    def definir_imagenes(self) -> None:
        ''' Método encargado de crear un diccionario de listas 
            de sprites por cada movimiento de LoboHorizontal'''
        self.sprites_movimiento = {}
        for movimiento in SPRITES_LOBO_HORIZONTAL:
            lista_sprites = []
            for sprite in SPRITES_LOBO_HORIZONTAL[movimiento]:
                path_sprite = path.join(*PATH_SPRITES, sprite)
                pixeles_sprite = QPixmap(path_sprite)
                lista_sprites.append(pixeles_sprite)
            self.sprites_movimiento[movimiento] = lista_sprites

    def crear_timer_animacion(self) -> None:
        ''' Método encargado de crear un timer encargado de 
            cambiar la sprite para simular la animación'''
        self.indice_sprite_actual = 0
        self.timer_animacion = QTimer(self)
        self.timer_animacion.setInterval(int(self.tiempo_movimiento/3))
        self.timer_animacion.timeout.connect(self.actualizar_sprite)

    def mover(self, posicion, key) -> None:
        ''' Método encargado de realizar la animacion de movimiento,
            iniciar el timer correspondientse y setear las sprites 
            según dirección'''
        self.property_animacion = QPropertyAnimation(self, b'pos')
        self.property_animacion.finished.connect(self.animacion_terminada)
        self.property_animacion.setDuration(self.tiempo_movimiento)
        self.property_animacion.setStartValue(QPoint(self.x, self.y))
        self.property_animacion.setEndValue(QPoint(*posicion))
        self.x, self.y = posicion
        if key == 'A':
            self.sprites_actual = self.sprites_movimiento['izquierda']
        elif key == 'D':
            self.sprites_actual = self.sprites_movimiento['derecha']

        self.timer_animacion.start()
        self.property_animacion.start()

    def actualizar_sprite(self) -> None:
        '''Método target del timer que cambia sprites'''
        indice_sprite = self.indice_sprite_actual % 3
        self.setPixmap(self.sprites_actual[indice_sprite].scaled(50, 50))
        self.indice_sprite_actual += 1

    def animacion_terminada(self) -> None:
        ''' Método encargado de stetear sprite principal y 
            condiciones al terminar un movimiento'''
        self.movimiento = False
        self.timer_animacion.stop()

    def cambiar_tiempo(self,velocidad:float):
        self.velocidad=velocidad
        self.tiempo_movimiento = int((1/self.velocidad)*1000)
        self.timer_animacion.setInterval(int(self.tiempo_movimiento/3))
        self.property_animacion.setDuration(self.tiempo_movimiento)

    def mousePressEvent(self, evento: QMouseEvent) -> None:
        if evento.button() == Qt.MouseButton.LeftButton:
            self.senal_click.emit()
