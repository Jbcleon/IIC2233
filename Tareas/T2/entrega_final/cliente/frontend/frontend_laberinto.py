from PyQt6.QtCore import Qt, pyqtSignal, QTimer
from PyQt6.QtWidgets import (QWidget, QLabel, QVBoxLayout, QGridLayout)
from PyQt6.QtGui import QPixmap, QMouseEvent
from frontend.frontend_personajes import ConejoChico, LoboHorizontal, LoboVertical
from frontend.frontend_elementos import Canon, Bomba, Zanahoria, Explosion
from parametros import (TAMANO_LABERINTO, ANCHO_LABERINTO, LARGO_LABERINTO,
                        PATH_SPRITES, TIPO_CANONES,
                        TIPO_BOMBAS, TIPO_ZANAHORIAS)

from os import path


class Laberinto(QWidget):
    senal_avisar_click = pyqtSignal(tuple)
    senal_click_invalido = pyqtSignal()

    def __init__(self, parent) -> None:
        super().__init__(parent=parent)
        self.elementos_grilla = {}
        self.personajes_elementos = {}
        self.elementos_explosion = {}
        self.uso_item = False
        self.init_gui()

    def init_gui(self):
        self.setGeometry(200, 200, TAMANO_LABERINTO[0], TAMANO_LABERINTO[1])
        self.definir_widgets()

    def definir_widgets(self) -> None:
        '''Método encargado de instanciar cada widget y layout deentro de Laberinto'''
        layout_general = QVBoxLayout()
        self.laberinto = self.instanciar_grilla_laberinto()
        layout_general.addLayout(self.laberinto)
        layout_general.setSpacing(0)
        self.setLayout(layout_general)

    def instanciar_grilla_laberinto(self) -> QGridLayout:
        ''' Método encargado de crear grilla del tamaño del laberinto
            Con labels vacías'''
        grilla = QGridLayout()
        posiciones = [(i, j) for i in range(ANCHO_LABERINTO)
                      for j in range(LARGO_LABERINTO)]

        for posicion in posiciones:
            elemento = CeldaClickeable(self, posicion)
            elemento.senal_click.connect(self.aviso_click)
            elemento.setGeometry(0, 0, 50, 50)
            self.elementos_grilla[str(posicion)] = elemento
            grilla.addWidget(elemento, *posicion)
        grilla.setSpacing(0)
        return grilla

    def definir_elemento_grilla(self, i: int, j: int, tipo: str) -> None:
        '''Método que asigna sprite según el tipo de elemento en laberinto'''
        if tipo == 'Pared':
            pixeles = QPixmap(path.join(*PATH_SPRITES, 'bloque_pared.jpeg'))
        elif tipo == 'Fondo':
            pixeles = QPixmap(path.join(*PATH_SPRITES, 'bloque_fondo.jpeg'))
        label = self.elementos_grilla[str((i, j))]
        label.setPixmap(pixeles.scaled(50, 50))
        label.tipo = tipo
        label.setScaledContents(True)

    def cambio_bool_uso_item_celdas(self):
        if not self.uso_item:
            self.uso_item = True
            for i in range(ANCHO_LABERINTO):
                for j in range(LARGO_LABERINTO):
                    posicion = str((i, j))
                    label = self.elementos_grilla[posicion]
                    label.uso_item = True
        elif self.uso_item:
            self.uso_item = False
            for i in range(ANCHO_LABERINTO):
                for j in range(LARGO_LABERINTO):
                    posicion = str((i, j))
                    label = self.elementos_grilla[posicion]
                    label.uso_item = False

    def eliminar_elementos_grilla(self) -> None:
        '''Método que elimina los pixmap de cada label'''
        for i in range(ANCHO_LABERINTO):
            for j in range(LARGO_LABERINTO):
                label = self.elementos_grilla[str((i, j))]
                label.clear()

    def aparecer_personajes(self, id_elemento: int, x: int, y: int, tipo: str) -> None:
        ''' Método encargado de crear labels personalizadas según corresponda
            y guardarlas en un diccionario'''
        if tipo == 'C':
            personaje = ConejoChico(self, x, y, id_elemento)
            personaje.show()
            self.personajes_elementos[id_elemento] = personaje
        elif tipo == 'LV':
            personaje = LoboVertical(self, x, y, id_elemento)
            self.personajes_elementos[id_elemento] = personaje
            personaje.show()
        elif tipo == 'LH':
            personaje = LoboHorizontal(self, x, y, id_elemento)
            self.personajes_elementos[id_elemento] = personaje
            personaje.show()
        elif tipo in TIPO_CANONES:
            canon = Canon(self, x, y, id_elemento, tipo)
            self.personajes_elementos[id_elemento] = canon
            canon.show()
        elif tipo in TIPO_BOMBAS:
            bomba = Bomba(self, x, y, id_elemento, tipo)
            self.personajes_elementos[id_elemento] = bomba
            bomba.show()
        elif tipo in TIPO_ZANAHORIAS:
            zanahoria = Zanahoria(self, x, y, id_elemento, tipo)
            self.personajes_elementos[id_elemento] = zanahoria
            zanahoria.show()

        self.personajes_elementos[id_elemento].senal_click.connect(
            self.avisar_click_invalido)

    def eliminar_personajes(self) -> None:
        '''Método encargado de eliminar cada label y limpiar diccionario'''
        for elemento in self.personajes_elementos.values():
            elemento.deleteLater()
        self.personajes_elementos.clear()

    def eliminar_elementos_con_movimiento(self, lista_id: list) -> None:
        '''Método encargado de eliminar labels según id en el diccionario'''
        for id_elemento in lista_id:
            if id_elemento != 0:
                self.personajes_elementos[id_elemento].deleteLater()
                del self.personajes_elementos[id_elemento]

    def eliminar_elemento(self, id_elemento):
        elemento = self.personajes_elementos[id_elemento]
        elemento.deleteLater()
        del self.personajes_elementos[id_elemento]

    def mover_elemento(self, id_personaje: int, posicion: tuple, key: str) -> None:
        '''Método encargado de llamar al método mover de cada elemento'''
        personaje = self.personajes_elementos[id_personaje]
        if key == 'W':
            personaje.mover(posicion, key)
        elif key == 'A':
            personaje.mover(posicion, key)
        elif key == 'S':
            personaje.mover(posicion, key)
        elif key == 'D':
            personaje.mover(posicion, key)

    def conejo_en_movimiento(self) -> bool:
        '''Método encargado de retornar si ConejoChico se esta moviendo o no'''
        conejo = self.personajes_elementos[0]
        return conejo.en_movimiento()

    def ocultar_labels(self) -> None:
        '''Método encargado de ocultar todas las label'''
        for elemento in self.personajes_elementos.values():
            elemento.hide()

    def ocultar_elemento(self, id_elemento: int) -> None:
        '''Método encargado de ocultar elemento según id'''
        self.personajes_elementos[id_elemento].hide()

    def mostrar_elemento(self, id_elemento: int, x: int, y: int) -> None:
        '''Método encargado de hacer aparecer elemento según id'''
        self.personajes_elementos[id_elemento].x = x
        self.personajes_elementos[id_elemento].y = y
        self.personajes_elementos[id_elemento].show()

    def definir_sprite_principal(self) -> None:
        '''Método encargado de que se establezca sprite principal de Conejo'''
        conejo = self.personajes_elementos[0]
        conejo.establecer_sprite_principal()

    def aviso_click(self, posicion: tuple) -> None:
        self.senal_avisar_click.emit(posicion)

    def avisar_click_invalido(self):
        self.senal_click_invalido.emit()

    def aparecer_sprite_bomba(self, posicion: tuple, tipo: str, id_elemento: int) -> None:
        i, j = posicion
        x = (50*j)+15
        y = (50*i)+15
        explosión = Explosion(self, x, y, tipo, id_elemento)
        explosión.show()
        self.elementos_explosion[id_elemento] = explosión

        for elemento in self.personajes_elementos.values():
            elemento.raise_()
    
    def cambiar_tiempo_lobo(self,id_elemento,velocidad):
        lobo=self.personajes_elementos[id_elemento]
        lobo.cambiar_tiempo(velocidad)
    
    def ocultar_sprite_bombas(self):
        if len(self.elementos_explosion)>0:
            for elemento in self.elementos_explosion.values():
                elemento.hide()


class CeldaClickeable(QLabel):
    senal_click = pyqtSignal(tuple)

    def __init__(self, parent, posicion: tuple):
        super().__init__(parent=parent)
        self.posicion = posicion
        self.uso_item = False
        self.tipo = None

    def mousePressEvent(self, evento: QMouseEvent) -> None:
        if evento.button() == Qt.MouseButton.LeftButton:
            if self.uso_item:
                self.senal_click.emit(self.posicion)
