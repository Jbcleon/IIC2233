from PyQt6.QtCore import QObject, QTimer, pyqtSignal
import backend.parametros_backend as p


class Icono(QObject):
    identificador = 0

    def __init__(self, tamaño, senal_modificar, direccion: int):
        super().__init__()
        self.id = Icono.identificador
        Icono.identificador += 1

        self.tamaño = tamaño
        self.senal_modificar = senal_modificar
        self.direccion = direccion

        self.timer_modificar = QTimer(self)
        self.timer_modificar.timeout.connect(self.modificar)
        self.timer_modificar.setInterval(10)

    def modificar(self):
        self.tamaño += self.direccion
        if self.tamaño == 75:
            self.direccion *= -1
        if self.tamaño == 25:
            self.direccion *= -1
        self.senal_modificar.emit(self.id, self.tamaño)

    def start(self):
        self.timer_modificar.start()


class Juego(QObject):
    senal_modificar_icono = pyqtSignal(int, int)

    def __init__(self):
        super().__init__()
        self.todos = {}

    def empezar(self):
        for icono in self.todos.values():
            icono.start()

    def detener(self):
        for icono in self.todos.values():
            icono.timer_modificar.stop()

    def crear_iconos(self):
        for cuadrado in p.CUADRADOS:
            tamaño = cuadrado["tamaño"]
            direccion = cuadrado["direccion"]

            icono = Icono(tamaño, self.senal_modificar_icono, int(direccion))
            self.todos[icono.id] = icono
