
from PyQt6.QtWidgets import (QWidget, QLabel, QPushButton, QVBoxLayout,
                             QApplication, )
from PyQt6.QtGui import QPixmap, QFont, QPalette
from PyQt6.QtCore import Qt
from parametros import (TAMANO_LABERINTO, COLOR_FONDO_STR, COLOR_ROSADO_FUERTE_STR,
                        RGBA_COLOR_FONDO, COLOR_BORDE_BOTONES_JUEGO_STR)


from os import path


class Final(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.init_gui()

    def init_gui(self):
        '''Se definen los parametros iniciales de la ventana y se llama a los métodos'''
        self.setGeometry(200, 200, TAMANO_LABERINTO[0], 400)
        self.definir_fondo()
        self.definir_widgets()

    def definir_fondo(self):
        '''Método encargado de definir QPallete para asignar un color al fondo'''
        palette_fondo = QPalette()
        palette_fondo.setColor(self.backgroundRole(), RGBA_COLOR_FONDO)
        self.setPalette(palette_fondo)
        self.setAutoFillBackground(True)

    def definir_widgets(self) -> None:
        '''Método encargado de instanciar cada widget y layout deentro de Final'''
        layout_general = QVBoxLayout()
        self.logo = self.instanciar_label_logo()
        self.titulo = self.instanciar_label_titulo()
        self.label_usuario_puntaje = self.instanciar_label_usuario_puntaje()
        self.boton_salir = self.instanciar_boton_salir()
        layout_general.addStretch(1)
        layout_general.addWidget(self.logo)
        layout_general.addStretch(1)
        layout_general.addWidget(self.titulo)
        layout_general.addStretch(1)
        layout_general.addWidget(self.label_usuario_puntaje)
        layout_general.addStretch(1)
        layout_general.addWidget(self.boton_salir)
        layout_general.addStretch(1)
        self.setLayout(layout_general)

    def instanciar_label_logo(self) -> QLabel:
        '''Método encargado de fijar pixmap de Logo'''
        label_logo = QLabel(self)
        ruta_logo = path.join('assets', 'sprites', 'logo.png')
        pixeles_logo = QPixmap(ruta_logo)
        label_logo.setPixmap(pixeles_logo)
        label_logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        return label_logo

    def instanciar_label_titulo(self) -> QLabel:
        '''Método encargado de crear una QLabel para el titulo de Final'''
        label_titulo = QLabel()
        label_titulo.setTextFormat(Qt.TextFormat(1))
        label_titulo.setStyleSheet(
            f'''color: {COLOR_ROSADO_FUERTE_STR};
                border: 0px ; 
                border-radius: 0px;''')
        label_titulo.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        label_titulo.setFont(QFont('Times New Roman', 80))
        return label_titulo

    def instanciar_label_usuario_puntaje(self) -> QLabel:
        '''Método encargado de crear una QLabel para el texto de puntaje y usuario'''
        label_usuario_puntaje = QLabel()
        label_usuario_puntaje.setTextFormat(Qt.TextFormat(1))
        label_usuario_puntaje.setStyleSheet(
            f'''color: {COLOR_ROSADO_FUERTE_STR};
                border: 0px ; 
                border-radius: 0px;''')
        label_usuario_puntaje.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        label_usuario_puntaje.setFont(QFont('Times New Roman', 60))
        return label_usuario_puntaje

    def instanciar_boton_salir(self) -> QPushButton:
        '''Método que crea un QPushButton encargado de cerrar la ventana'''
        boton_salir = QPushButton('Salir', self)
        boton_salir.setFont(QFont('Times New Roman', 25))
        boton_salir.resize(boton_salir.sizeHint())
        boton_salir.setStyleSheet(
            f'''color: {COLOR_FONDO_STR}; 
            width:150px; 
            height: 40px;
            background-color: {COLOR_ROSADO_FUERTE_STR};
            border: 3px solid {COLOR_BORDE_BOTONES_JUEGO_STR}; 
            border-radius: 23px;''')
        boton_salir.clicked.connect(QApplication.quit)
        return boton_salir
