
from PyQt6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QStackedWidget, QVBoxLayout, QLabel
from PyQt6.QtGui import QPalette, QKeyEvent, QShortcut, QKeySequence, QFont
from PyQt6.QtCore import Qt, pyqtSignal, QUrl, QTimer
from PyQt6.QtMultimedia import QSoundEffect
from parametros import (RGBA_COLOR_FONDO,
                        TAMANO_VENTANA_JUEGO,
                        PATH_SONIDOS, COLOR_FONDO_STR,
                        COLOR_ROSADO_LETRAS_JUEGO_STR)
from os import path
from frontend.frontend_menu import Menu
from frontend.frontend_laberinto import Laberinto
from frontend.frontend_final import Final


class VentanaJuego(QMainWindow):
    senal_mover_conejo = pyqtSignal(str)
    senal_cheatcode_eliminar_villanos = pyqtSignal()
    senal_cheatcode_tiempo_vidas = pyqtSignal()
    senal_recoger_item = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.uso_item = False
        self.init_gui()

    def init_gui(self) -> None:
        '''Método encargado de definir parametros iniciales y llamar a métodos'''
        self.setGeometry(
            200, 200, TAMANO_VENTANA_JUEGO[0], TAMANO_VENTANA_JUEGO[1])
        self.setFixedSize(1200, 850)
        self.setWindowTitle('DCConejoChicoJuego')
        self.definir_fondo()
        self.definir_widgets()
        self.definir_cheatcodes()
        self.crear_sonido_derrota()
        self.crear_sonido_victoria()

    def definir_fondo(self) -> None:
        '''Método encargado de definir QPallete para asignar un color al fondo'''
        palette_fondo = QPalette()
        palette_fondo.setColor(self.backgroundRole(), RGBA_COLOR_FONDO)
        self.setPalette(palette_fondo)
        self.setAutoFillBackground(True)

    def definir_widgets(self) -> None:
        '''Método encargado de instanciar cada widget y layout deentro de VentanaJuego'''

        self.widget_apilado = QStackedWidget(self)
        self.widget_juego = QWidget()
        layout_juego = QHBoxLayout()
        self.menu = Menu(self)
        self.laberinto = Laberinto(self)
        layout_juego.addStretch(1)
        layout_juego.addWidget(self.menu)
        layout_juego.addWidget(self.laberinto)
        layout_juego.setSpacing(0)
        layout_juego.addStretch(1)
        self.widget_juego.setLayout(layout_juego)
        self.widget_apilado.addWidget(self.widget_juego)
        self.widget_final = QWidget()
        self.final = Final()
        layout_final = QVBoxLayout()
        layout_final.addWidget(self.final)
        self.widget_final.setLayout(layout_final)
        self.widget_apilado.addWidget(self.widget_final)
        self.setCentralWidget(self.widget_apilado)
        self.instanciar_label_aviso()

    def instanciar_label_aviso(self) -> QLabel:
        '''Método encargado de crear una QLabel para el aviso al hacer click'''
        self.label_aviso = QLabel('<b>Casilla inválida</b>', self)
        self.label_aviso.setTextFormat(Qt.TextFormat(1))
        self.label_aviso.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_aviso.setFont(QFont('Times New Roman', 40))
        self.label_aviso.setStyleSheet(f'''color: {COLOR_ROSADO_LETRAS_JUEGO_STR};
                                       background-color: {COLOR_FONDO_STR};''')
        self.label_aviso.setGeometry(630, 350, 300, 50)
        self.label_aviso.raise_()
        self.label_aviso.hide()

    def definir_cheatcodes(self) -> None:
        '''Método encargado de crear QShotcut para cada cheatcode'''
        self.eliminar_villanos = QShortcut(QKeySequence("K,I,L"), self)
        self.eliminar_villanos.activated.connect(
            self.avisar_cheatcode_enemigos)
        self.tiempo_vidas_infinitas = QShortcut(QKeySequence('I,N,F'), self)
        self.tiempo_vidas_infinitas.activated.connect(
            self.avisar_cheatcode_tiempo_vida)

    def crear_sonido_derrota(self) -> None:
        '''Método encargado de crear sonido de derrota'''
        self.sonido_derrota_wav = QSoundEffect(self)
        url_sonido = QUrl.fromLocalFile(
            path.join(*PATH_SONIDOS, 'derrota.wav'))
        self.sonido_derrota_wav.setSource(url_sonido)

    def crear_sonido_victoria(self) -> None:
        '''Método encargado de crear sonido de victoria'''
        self.sonido_victoria_wav = QSoundEffect(self)
        url_sonido = QUrl.fromLocalFile(
            path.join(*PATH_SONIDOS, 'victoria.wav'))
        self.sonido_victoria_wav.setSource(url_sonido)

    def keyPressEvent(self, event: QKeyEvent) -> None:
        ''' Se reescribe método KeyPressEvent encargado de avisar que se debe
            mover conejo,que se debe pausar el juego y recoger un item'''
        if len(self.laberinto.personajes_elementos) != 0:
            if not self.laberinto.conejo_en_movimiento():
                if event.key() == Qt.Key.Key_W and not event.isAutoRepeat():
                    self.senal_mover_conejo.emit("W")
                elif event.key() == Qt.Key.Key_A and not event.isAutoRepeat():
                    self.senal_mover_conejo.emit("A")
                elif event.key() == Qt.Key.Key_S and not event.isAutoRepeat():
                    self.senal_mover_conejo.emit("S")
                elif event.key() == Qt.Key.Key_D and not event.isAutoRepeat():
                    self.senal_mover_conejo.emit("D")
            if event.key() == Qt.Key.Key_P and not event.isAutoRepeat():
                self.menu.senal_pausar_juego.emit()
            if event.key() == Qt.Key.Key_G and not event.isAutoRepeat():
                self.senal_recoger_item.emit()

    def actualizar_label_tiempo(self, tiempo: int) -> None:
        '''Método encargado de actualizar label tiempo'''
        self.menu.actualizar_label_tiempo(tiempo)

    def actualizar_label_vidas(self, vidas: int) -> None:
        '''Método encargado de actualizar label vidas'''
        self.menu.actualizar_label_vidas(vidas)

    def empezar_sonido_derrota(self) -> None:
        '''Método encargado de llamar al método play de sonido derrota'''
        if not self.sonido_derrota_wav.isPlaying():
            self.sonido_derrota_wav.play()

    def parar_sonido_derrota(self) -> None:
        '''Método encargado de llamar al método stop de sonido derrota'''
        if self.sonido_derrota_wav.isPlaying():
            self.sonido_derrota_wav.stop()

    def empezar_sonido_victoria(self) -> None:
        '''Método encargado de llamar al método play de sonido victoria'''
        if not self.sonido_victoria_wav.isPlaying():
            self.sonido_victoria_wav.play()

    def parar_sonido_victoria(self) -> None:
        '''Método encargado de llamar al método stop de sonido victoria'''
        if self.sonido_victoria_wav.isPlaying():
            self.sonido_victoria_wav.stop()

    def mostrar_final(self, texto, usuario: str, puntaje: float) -> None:
        '''Método encargado se cambiar textos de label y mostrar ventana final'''
        self.final.titulo.setText(f'<b>¡¡¡¡¡¡¡{texto}!!!!!!!</b')
        self.final.label_usuario_puntaje.setText(
            f'{usuario}: {puntaje} puntos')
        self.widget_apilado.setCurrentIndex(1)

    def avisar_cheatcode_enemigos(self) -> None:
        '''Método encargado de avisar que se debe activar el cheatcode'''
        self.senal_cheatcode_eliminar_villanos.emit()

    def avisar_cheatcode_tiempo_vida(self) -> None:
        '''Método encargado de avisar que se debe activar el cheatcode'''
        self.senal_cheatcode_tiempo_vidas.emit()

    def cambio_bool_uso_item_celdas(self):
        if not self.uso_item:
            self.uso_item = True
        elif self.uso_item:
            self.uso_item = False

    def mostrar_label_invalida(self):
        if self.uso_item:
            self.label_aviso.show()
            QTimer.singleShot(1000, self.ocultar_label_invalida)

    def ocultar_label_invalida(self):
        self.label_aviso.hide()
