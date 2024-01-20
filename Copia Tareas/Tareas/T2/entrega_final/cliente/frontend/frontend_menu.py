
from PyQt6.QtWidgets import (QWidget, QLabel, QPushButton, QVBoxLayout,
                             QHBoxLayout, QGroupBox, QApplication, QGridLayout,)
from PyQt6.QtGui import QFont, QPalette, QMouseEvent, QPixmap
from PyQt6.QtCore import Qt, pyqtSignal
from parametros import (
    TAMANO_MENU, COLOR_FONDO_STR, RGBA_COLOR_FONDO, COLOR_ROSADO_LETRAS_JUEGO_STR,
    COLOR_BORDE_BOTONES_JUEGO_STR, COLOR_FONDO_INVENTARIO_STR, ANCHO_INVENTARIO,
    LARGO_INVENTARIO, PATH_SPRITES)
from os import path


class Menu(QWidget):
    senal_pausar_juego = pyqtSignal()
    senal_usar_item = pyqtSignal(str)

    def __init__(self, parent) -> None:
        super().__init__(parent=parent)
        self.espacios_inventario = {}
        self.init_gui()

    def init_gui(self):
        '''Se definen los parametros iniciales de la ventana y se llama a los métodos'''
        self.setGeometry(200, 200, TAMANO_MENU[0], TAMANO_MENU[1])
        self.definir_fondo()
        self.definir_widgets()

    def definir_fondo(self) -> None:
        '''Método encargado de definir QPallete para asignar un color al fondo'''
        palette_fondo = QPalette()
        palette_fondo.setColor(self.backgroundRole(), RGBA_COLOR_FONDO)
        self.setPalette(palette_fondo)
        self.setAutoFillBackground(True)

    def definir_widgets(self) -> None:
        '''Método encargado de instanciar cada widget y layout deentro de Menú'''
        layout_general = QVBoxLayout()
        layout_botones = QHBoxLayout()
        layout_inventario = QVBoxLayout()
        self.label_tiempo = self.instanciar_label_tiempo()
        self.label_vidas = self.instanciar_label_vidas()
        self.boton_pausa = self.instanciar_boton_pausa()
        self.boton_salir = self.instanciar_boton_salir()
        self.inventario = self.instanciar_box_inventario()
        self.grilla_inventario = self.instanciar_grilla_items_inventario()
        self.titulo_inventario = self.instanciar_label_titulo_inventario()
        layout_inventario.addWidget(self.titulo_inventario)
        layout_inventario.addLayout(self.grilla_inventario)
        layout_inventario.addStretch(1)
        self.inventario.setLayout(layout_inventario)
        layout_botones.addStretch(1)
        layout_botones.addWidget(self.boton_salir)
        layout_botones.addStretch(1)
        layout_botones.addWidget(self.boton_pausa)
        layout_botones.addStretch(1)
        layout_general.addStretch(1)
        layout_general.addWidget(self.label_tiempo)
        layout_general.addWidget(self.label_vidas)
        layout_general.addLayout(layout_botones)
        layout_general.addWidget(self.inventario)
        layout_general.addStretch(1)
        self.setLayout(layout_general)

    def instanciar_label_tiempo(self) -> QLabel:
        '''Método que crea una QLabel para el tiempo'''
        label_tiempo = QLabel('<b>Tiempo:</b>', self)
        label_tiempo.setTextFormat(Qt.TextFormat(1))
        label_tiempo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label_tiempo.setFont(QFont('Times New Roman', 35))
        label_tiempo.setStyleSheet(f"color: {COLOR_ROSADO_LETRAS_JUEGO_STR}")
        return label_tiempo

    def instanciar_label_vidas(self) -> QLabel:
        '''Método que crea una QLabel para vidas'''
        label_vidas = QLabel('<b>Vidas restantes: </b>', self)
        label_vidas.setTextFormat(Qt.TextFormat(1))
        label_vidas.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label_vidas.setFont(QFont('Times New Roman', 35))
        label_vidas.setStyleSheet(f"color: {COLOR_ROSADO_LETRAS_JUEGO_STR}")
        return label_vidas

    def instanciar_boton_salir(self) -> QPushButton:
        '''Método que crea un QPushButton encargado de cerrar lel juego'''
        boton_salir = QPushButton('Salir', self)
        boton_salir.setFont(QFont('Times New Roman', 25))
        boton_salir.resize(boton_salir.sizeHint())
        boton_salir.setStyleSheet(
            f'''color: {COLOR_FONDO_STR}; 
            width:150px; 
            height: 40px;
            background-color: {COLOR_ROSADO_LETRAS_JUEGO_STR};
            border: 3px solid {COLOR_BORDE_BOTONES_JUEGO_STR}; 
            border-radius: 23px;''')
        boton_salir.clicked.connect(QApplication.quit)
        return boton_salir

    def instanciar_boton_pausa(self) -> QPushButton:
        '''Método que crea un QPushButton encagardo de pausar el juego'''
        boton_pausa = QPushButton('Pausa', self)
        boton_pausa.setFont(QFont('Times New Roman', 25))
        boton_pausa.resize(boton_pausa.sizeHint())
        boton_pausa.setStyleSheet(
            f'''color: {COLOR_FONDO_STR}; 
            width:150px; 
            height: 40px;
            background-color: {COLOR_ROSADO_LETRAS_JUEGO_STR};
            border: 3px solid {COLOR_BORDE_BOTONES_JUEGO_STR}; 
            border-radius: 23px;''')
        boton_pausa.clicked.connect(self.pausar_juego)
        return boton_pausa

    def instanciar_box_inventario(self) -> QGroupBox:
        '''Método encargado de crear un QGroupBox para inventario'''
        box_inventario = QGroupBox(self)
        box_inventario.setStyleSheet(
            f'''background-color: {COLOR_FONDO_INVENTARIO_STR}; 
                border-radius: 30px;
                height: 600px;''')
        return box_inventario

    def instanciar_grilla_items_inventario(self) -> QGridLayout:
        ''' Método encargado de crear grilla para inventario
            Con labels vacías'''
        grilla = QGridLayout()
        posiciones = [(i, j) for i in range(ANCHO_INVENTARIO)
                      for j in range(LARGO_INVENTARIO)]

        for posicion in posiciones:
            elemento = ItemClickeable(self)
            elemento.senal_click.connect(self.usar_item)
            elemento.setGeometry(0, 0, 100, 100)
            elemento.setMinimumSize(100, 100)
            self.espacios_inventario[str(posicion)] = elemento
            grilla.addWidget(elemento, *posicion)
        grilla.setSpacing(0)
        grilla.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        return grilla

    def aparecer_item_inventario(self, tipo: str) -> None:
        label_vacia = None
        label_vacia_encontrada = False
        for i in range(ANCHO_INVENTARIO):
            for j in range(LARGO_INVENTARIO):
                label: QLabel = self.espacios_inventario[str((i, j))]
                posicion = str((i, j))
                if label.pixmap().isNull():
                    label_vacia_encontrada = True
                    label_vacia: QLabel = label
                    break
            if label_vacia_encontrada:
                break

        if label_vacia != None:
            if tipo == 'BM':
                sprite = 'manzana.png'
            elif tipo == 'BC':
                sprite = 'congelacion.png'
            path_sprite = path.join(*PATH_SPRITES, sprite)
            pixeles = QPixmap(path_sprite)
            label_vacia.setPixmap(pixeles.scaled(100, 100))
            label_vacia.tipo = tipo
            self.espacios_inventario[posicion] = label_vacia

    def instanciar_label_titulo_inventario(self) -> QLabel:
        '''Método encargado de crear una QLabel para el titulo de inventario'''
        label_titulo_inventario = QLabel('<b>Inventario</b>')
        label_titulo_inventario.setTextFormat(Qt.TextFormat(1))
        label_titulo_inventario.setStyleSheet(
            f'''color: {COLOR_ROSADO_LETRAS_JUEGO_STR};
                border: 0px ; 
                border-radius: 0px;''')
        label_titulo_inventario.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        label_titulo_inventario.setFont(QFont('Times New Roman', 40))
        return label_titulo_inventario

    def actualizar_label_tiempo(self, tiempo) -> None:
        '''Método encargado de actualizar label tiempo según señal'''
        self.label_tiempo.setText(f'<b>Tiempo: {tiempo} s</b>')

    def actualizar_label_vidas(self, vidas) -> None:
        '''Método encargado de actualizar label vidas según señal'''
        self.label_vidas.setText(f'<b>Vidas restantes: {vidas} </b>')

    def pausar_juego(self) -> None:
        '''Método encargado de avisar que se debe pausar el juego'''
        self.senal_pausar_juego.emit()

    def usar_item(self, tipo) -> None:
        self.senal_usar_item.emit(tipo)


class ItemClickeable(QLabel):
    senal_click = pyqtSignal(str)

    def __init__(self, parent):
        super().__init__(parent=parent)
        self.tipo = None

    def mousePressEvent(self, evento: QMouseEvent) -> None:
        if evento.button() == Qt.MouseButton.LeftButton:
            if not self.pixmap().isNull():
                self.senal_click.emit(self.tipo)
                self.clear()
                self.tipo = None
