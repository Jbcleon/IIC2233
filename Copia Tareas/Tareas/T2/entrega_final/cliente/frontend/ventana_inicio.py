from PyQt6.QtWidgets import (QWidget, QLabel, QPushButton, QLineEdit,
                             QVBoxLayout, QHBoxLayout, QGroupBox,
                             QApplication, QDialog)
from PyQt6.QtGui import QPixmap, QFont, QPalette
from PyQt6.QtCore import Qt, pyqtSignal
from parametros import (COLOR_FONDO_STR,
                        COLOR_ROSADO_FUERTE_STR,
                        COLOR_ROSADO_SUAVE_STR,
                        RGBA_COLOR_FONDO,REGLAS_USUARIO, 
                        TAMANO_VENTANA_INICIO)
from os import path



class VentanaInicio(QWidget):
    senal_validacion_usuario = pyqtSignal(str)

    def __init__(self) -> None:
        super().__init__()
        self.init_gui()

    def init_gui(self) -> None:
        '''Método encargado de definir parametros iniciales y llamar a métodos'''
        self.setGeometry(
            200, 200, TAMANO_VENTANA_INICIO[0], TAMANO_VENTANA_INICIO[1])
        self.setWindowTitle('DCConejoChicoInicio')
        self.definir_fondo()
        self.definir_widgets()

    def definir_fondo(self) -> None:
        '''Método encargado de definir QPallete para asignar un color al fondo'''
        self.palette_fondo = QPalette()
        self.palette_fondo.setColor(self.backgroundRole(), RGBA_COLOR_FONDO)
        self.setPalette(self.palette_fondo)
        self.setAutoFillBackground(True)

    def definir_widgets(self) -> None:
        '''Método encargado de instanciar cada widget y layout dentro de Ventana Inicio'''
        layout_general = QVBoxLayout()
        layout_botones = QHBoxLayout()
        layout_salon_fama = QVBoxLayout()
        self.logo = self.instanciar_label_logo()
        self.subtitulo = self.instanciar_label_subtitulo()
        self.input_usuario = self.instanciar_input_usuario()
        self.boton_ingresar = self.instanciar_boton_ingresar()
        self.boton_reglas = self.instanciar_boton_reglas()
        self.boton_salir = self.instanciar_boton_salir()
        self.salon_fama = self.instanciar_box_salon_fama()
        self.usuarios_salon = self.instanciar_lista_labels_usuarios()
        self.titulo_salon = self.instanciar_label_titulo_salon()
        layout_botones.addStretch(1)
        layout_botones.addWidget(self.boton_ingresar)
        layout_botones.addWidget(self.boton_reglas)
        layout_botones.addWidget(self.boton_salir)
        layout_botones.addStretch(1)
        layout_salon_fama.addStretch(1)
        layout_salon_fama.addWidget(self.titulo_salon)
        for label in self.usuarios_salon:
            layout_salon_fama.addWidget(label)
        layout_salon_fama.addStretch(1)
        self.salon_fama.setLayout(layout_salon_fama)
        layout_general = QVBoxLayout()
        layout_general.addStretch(1)
        layout_general.addWidget(self.logo)
        layout_general.addStretch(1)
        layout_general.addWidget(self.subtitulo)
        layout_general.addStretch(1)
        layout_general.addWidget(self.input_usuario)
        layout_general.addStretch(1)
        layout_general.addLayout(layout_botones)
        layout_general.addStretch(1)
        layout_general.addWidget(self.salon_fama)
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

    def instanciar_label_subtitulo(self) -> QLabel:
        '''Método encargado de crear una QLabel para el subtitulo'''
        label_subtitulo = QLabel('<b>¿Una partida?</b>', self)
        label_subtitulo.setTextFormat(Qt.TextFormat(1))
        label_subtitulo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        label_subtitulo.setFont(QFont('Times New Roman', 40))
        label_subtitulo.setStyleSheet(f"color: {COLOR_ROSADO_FUERTE_STR}")
        return label_subtitulo

    def instanciar_input_usuario(self) -> QLineEdit:
        ''' Método encargado de crear un QLineEdit para recibir
            input del usuario'''
        input_usuario = InputQLineEdit(self)
        input_usuario.setAlignment(Qt.AlignmentFlag.AlignCenter)
        input_usuario.setFont(QFont('Times New Roman', 30))
        input_usuario.setStyleSheet(
            f'''color: {COLOR_ROSADO_SUAVE_STR};
                background-color: white;
                border: 3px solid {COLOR_ROSADO_FUERTE_STR};
                border-radius: 24px; padding: 5px; width:500px;
                height: 40px ;''')
        input_usuario.setReadOnly(True)
        return input_usuario

    def instanciar_boton_ingresar(self) -> QPushButton:
        '''Método que crea un QPushButton encargado de ingresar al juego'''
        boton_ingresar = QPushButton('Ingresar', self)
        boton_ingresar.setFont(QFont('Times New Roman', 25))
        boton_ingresar.resize(boton_ingresar.sizeHint())
        boton_ingresar.setStyleSheet(
            f'''color: white; 
            width:150px; 
            height: 40px;
            background-color: {COLOR_ROSADO_FUERTE_STR};
            border: 3px solid {COLOR_ROSADO_SUAVE_STR}; 
            border-radius: 23px;''')
        boton_ingresar.clicked.connect(self.enviar_input_usuarios)
        return boton_ingresar

    def instanciar_boton_reglas(self) -> QPushButton:
        ''' Método que crea un QPushButton encargado de mostrar 
            una QDialog de reglas'''
        boton_reglas = QPushButton('Reglas', self)
        boton_reglas.setFont(QFont('Times New Roman', 25))
        boton_reglas.resize(boton_reglas.sizeHint())
        boton_reglas.setStyleSheet(
            f'''color: white; 
            width:150px; 
            height: 40px;
            background-color: {COLOR_ROSADO_FUERTE_STR};
            border: 3px solid {COLOR_ROSADO_SUAVE_STR}; 
            border-radius: 23px;''')
        boton_reglas.clicked.connect(self.ventana_reglas)
        return boton_reglas

    def instanciar_boton_salir(self) -> QPushButton:
        '''Método que crea un QPushButton encargado de cerrar la ventana'''
        boton_salir = QPushButton('Salir', self)
        boton_salir.setFont(QFont('Times New Roman', 25))
        boton_salir.resize(boton_salir.sizeHint())
        boton_salir.setStyleSheet(
            f'''color: white; 
            width:150px; 
            height: 40px;
            background-color: {COLOR_ROSADO_FUERTE_STR};
            border: 3px solid {COLOR_ROSADO_SUAVE_STR}; 
            border-radius: 23px;''')
        boton_salir.clicked.connect(QApplication.quit)
        return boton_salir

    def instanciar_box_salon_fama(self) -> QGroupBox:
        '''Método encargado de crear un QGroupBox para salón fama'''
        box_salon_fama = QGroupBox(self)
        box_salon_fama.setStyleSheet(
            f'''background-color: {COLOR_FONDO_STR};
                border: 10px solid {COLOR_ROSADO_FUERTE_STR}; 
                border-radius: 30px;
                height: 300px;''')
        return box_salon_fama

    def instanciar_lista_labels_usuarios(self) -> list:
        ''' Método encargado de crear una lista que guarda QLabel
            para usuarios de salon fama'''
        lista_labels_jugadores = self.crear_labels_usuarios(
            COLOR_ROSADO_FUERTE_STR)
        return lista_labels_jugadores

    def instanciar_label_titulo_salon(self) -> QLabel:
        ''' Método encargado de crear una QLabel para titulo de salon fama'''
        label_titulo_salon = QLabel('<b>Salón de la fama</b>')
        label_titulo_salon.setTextFormat(Qt.TextFormat(1))
        label_titulo_salon.setStyleSheet(
            f'''color: {COLOR_ROSADO_FUERTE_STR};
                border: 0px ; 
                border-radius: 0px;''')
        label_titulo_salon.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        label_titulo_salon.setFont(QFont('Times New Roman', 40))
        return label_titulo_salon

    def empezar(self) -> None:
        ''' Método encargado se llamar al método show '''
        self.show()

    def enviar_input_usuarios(self) -> None:
        '''Método encargado de emitir senal con el input de usuario'''
        usuario = self.input_usuario.text()
        self.senal_validacion_usuario.emit(usuario)

    def crear_labels_usuarios(self, color_rosado_fuerte: str) -> list:
        ''' Método encargado de crear lista de label para ser utilizadas
            con nombre de usuario'''
        lista_labels = []
        for i in range(1, 6):
            label = QLabel(f'{i}.')
            label.setFont(QFont('Times New Roman', 35))
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setStyleSheet(
                f"color: {color_rosado_fuerte};border: 0px ; border-radius: 0px;")
            lista_labels.append(label)
        return lista_labels

    def cambiar_line(self, texto: str):
        ''' Método encargado de cambiar el texto donde se recibe
            el input del usuario'''
        self.input_usuario.setText(texto)
        self.input_usuario.setReadOnly(True)

    def ventana_reglas(self):
        '''Método encargado de mostrar QDialog de reglas de usuario'''
        self.ventana_reglas = VentanaReglas()
        self.ventana_reglas.exec()

    def actualizar_salon_fama(self, lista_salon_fama: list):
        '''Método encargado de actualizar salon fama al inicio de la ventana'''
        for i in range(len(lista_salon_fama)):
            self.usuarios_salon[i].setText(lista_salon_fama[i])


class InputQLineEdit(QLineEdit):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setText('Ingrese su usuario')

    def mousePressEvent(self, event) -> None:
        ''' Método encargado de eliminar el texto y permitir
            que el usuario escriba al hacer click'''
        self.clear()
        self.setReadOnly(False)
        super().mousePressEvent(event)


class VentanaReglas(QDialog):
    def __init__(self) -> None:
        super().__init__()
        self.setGeometry(200, 200, 600, 600)
        self.setWindowTitle('Reglas Usuario')
        self.setFixedSize(800, 830)
        self.init_gui()

    def init_gui(self):
        ''' Método encargado de llamar a métodos que crean cada elemento
            de la ventana reglas'''
        self.definir_fondo()
        self.logo = self.instanciar_label_logo()
        self.titulo = self.instanciar_label_titulo()
        self.lista_reglas = self.instanciar_lista_labels_reglas()
        self.boton_aceptar = self.instanciar_boton_aceptar()
        self.layout_ventana = QVBoxLayout(self)
        self.layout_ventana.addStretch(1)
        self.layout_ventana.addWidget(self.logo)
        self.layout_ventana.addWidget(self.titulo)
        for label in self.lista_reglas:
            self.layout_ventana.addWidget(label)
        self.layout_ventana.addWidget(self.boton_aceptar)
        self.layout_ventana.addStretch(1)
        self.layout_ventana.setSpacing(50)
        self.setLayout(self.layout_ventana)

    def definir_fondo(self) -> None:
        '''Método encargado de definir QPallete para asignar un color al fondo'''
        self.palette_fondo = QPalette()
        self.palette_fondo.setColor(self.backgroundRole(), RGBA_COLOR_FONDO)
        self.setPalette(self.palette_fondo)
        self.setAutoFillBackground(True)

    def instanciar_label_logo(self) -> QLabel:
        '''Método encargado de fijar pixmap de Logo'''
        label_logo = QLabel(self)
        ruta_logo = path.join('assets', 'sprites', 'logo.png')
        pixeles_logo = QPixmap(ruta_logo)
        label_logo.setPixmap(pixeles_logo)
        label_logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        return label_logo

    def instanciar_label_titulo(self) -> QLabel:
        '''Método encargado de crear una QLabel para el titulo de Reglas'''
        titulo = QLabel(self)
        titulo.setText('<b>Reglas nombre de usuario</b>')
        titulo.setTextFormat(Qt.TextFormat(1))
        titulo.setStyleSheet(
            f'''color: {COLOR_ROSADO_FUERTE_STR};
                border: 0px ; 
                border-radius: 0px;''')
        titulo.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        titulo.setFont(QFont('Times New Roman', 40))
        return titulo

    def instanciar_boton_aceptar(self):
        '''Método que crea un QPushButton encargado de cerrar la ventana'''
        boton_aceptar = QPushButton(self)
        boton_aceptar.setText('Aceptar')
        boton_aceptar.setFont(QFont('Times New Roman', 25))
        boton_aceptar.resize(boton_aceptar.sizeHint())
        boton_aceptar.setStyleSheet(
            f'''color: white; 
            width:150px; 
            height: 40px;
            background-color: {COLOR_ROSADO_FUERTE_STR};
            border: 3px solid {COLOR_ROSADO_SUAVE_STR}; 
            border-radius: 23px;''')
        boton_aceptar.clicked.connect(self.accept)
        return boton_aceptar

    def crear_labels_reglas(self) -> list:
        ''' Método encargado de crear una lista de QLabel
            para reglas '''
        lista_labels = []
        for i in range(1, len(REGLAS_USUARIO)+1):
            label = QLabel(f'{i}. {REGLAS_USUARIO[i]}')
            label.setFont(QFont('Times New Roman', 35))
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setStyleSheet(
                f"color: {COLOR_ROSADO_FUERTE_STR};border: 0px ; border-radius: 0px;")
            lista_labels.append(label)
        return lista_labels

    def instanciar_lista_labels_reglas(self) -> list:
        ''' Método encargado de llamar al método que retorna
            una lista de QLabels reglas'''
        lista_labels_reglas = self.crear_labels_reglas()
        return lista_labels_reglas
