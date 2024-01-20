
from PyQt6.QtCore import QObject, QTimer, pyqtSignal


class LoboVertical(QObject):
    senal_colision = pyqtSignal()
    senal_morir_lobo = pyqtSignal(int)
    senal_cambiar_tiempo = pyqtSignal(int, float)

    def __init__(self, x: int, y: int, id: int, velocidad: float, senal_mover: pyqtSignal,
                 tablero: list[list], posicion_tablero: tuple, tipo: str) -> None:
        super().__init__()
        self.x = x
        self.y = y
        self.id = id
        self.tablero = tablero
        self.posicion_tablero = posicion_tablero
        self.senal_mover = senal_mover
        self.tipo = tipo
        self.pausa: bool = False
        self.velocidad: float = velocidad
        self.tiempo_movimiento: int = int((1/self.velocidad)*1000)
        self.senal_cambiar_tiempo.emit(self.id,self.velocidad)
        self.en_movimiento: bool = False
        self.direccion: str = 'abajo'
        self.key: str = 'S'
        self.reducciones=0
        self.guardar_posicion_inicial()
        self.definir_timer_movimiento()
        self.mover()

    def guardar_posicion_inicial(self) -> None:
        '''Método encargado de setear valores iniciales'''
        self.x_inicial = self.x
        self.y_inicial = self.y
        self.posicion_tablero_inicial = self.posicion_tablero

    def definir_timer_movimiento(self) -> None:
        '''Método encargado de crear timer que termina el movimiento entre casillas'''
        self.timer_movimiento = QTimer(self)
        self.timer_movimiento.setInterval(self.tiempo_movimiento)
        self.timer_movimiento.timeout.connect(self.ejecutar_movimiento)

    def ejecutar_movimiento(self) -> None:
        '''Método encargado de que se realice correctamente el movimiento'''
        i, j = self.posicion_tablero
        if self.direccion == 'arriba':
            posicion_nueva = (i-1, j)
        elif self.direccion == 'abajo':
            posicion_nueva = (i+1, j)

        validacion = self.validar_movimiento(posicion_nueva)
        if validacion:
            i_nuevo, j_nuevo = posicion_nueva
            self.tablero[i][j] = '-'
            self.tablero[i_nuevo][j_nuevo] = 'LV'
            self.posicion_tablero = (i_nuevo, j_nuevo)
            self.cambiar_posicion(self.direccion)
            self.senal_mover.emit(self.id, (self.x, self.y), self.key)
        else:
            if self.direccion == 'arriba':
                self.direccion = 'abajo'
                self.key = 'S'
            elif self.direccion == 'abajo':
                self.direccion = 'arriba'
                self.key = 'W'

    def mover(self) -> None:
        '''Método encargado de dar inicio al timer movimiento'''
        self.timer_movimiento.start()

    def validar_movimiento(self, posicion_nueva) -> bool:
        '''Método encargado de comprobar si el movimiento es válido y revisar si existe colisión'''
        i_nuevo, j_nuevo = posicion_nueva
        if self.tablero[i_nuevo][j_nuevo] == 'C':
            self.senal_colision.emit()
        elif self.tablero[i_nuevo][j_nuevo] == '-':
            return True
        elif self.tablero[i_nuevo][j_nuevo] == 'BM':
            self.morir()
        elif self.tablero[i_nuevo][j_nuevo] == 'BC':
            self.reducir_velocidad()
            return True

    def morir(self) -> None:
        i, j = self.posicion_tablero
        self.tablero[i][j] = '-'
        self.pausar_movimiento()
        self.senal_morir_lobo.emit(self.id)

    def reducir_velocidad(self) -> None:
        if self.reducciones<1:
            self.velocidad = self.velocidad*0.75
            self.tiempo_movimiento = int((1/self.velocidad)*1000)
            self.senal_cambiar_tiempo.emit(self.id, self.velocidad)
            self.timer_movimiento.stop()
            self.timer_movimiento.setInterval(self.tiempo_movimiento)
            self.timer_movimiento.start()
            self.reducciones+=1

    def cambiar_posicion(self, direccion) -> None:
        '''Método encargado se modificar la posición de ConejoChico según dirección'''
        if direccion == 'arriba':
            self.y -= 50
        elif direccion == 'abajo':
            self.y += 50

    def pausar_movimiento(self) -> None:
        '''Método encargado de pausar el timer de movimiento y que Lobo no se pueda mover'''
        if not self.pausa:
            self.pausa = True
            if self.timer_movimiento.isActive():
                self.timer_movimiento.stop()
        else:
            self.pausa = False
            self.timer_movimiento.start()

    def renaudar_movimiento(self) -> None:
        '''Método encargado de permitir que Lobo se mueva y restablecer timer'''
        if self.pausa:
            self.pausa = False
            if not self.timer_movimiento.isActive():
                self.timer_movimiento.start()

    def establecer_condiciones_iniciales(self) -> None:
        '''Método encargado de cambiar los valores a los iniciales guardados'''
        self.x = self.x_inicial
        self.y = self.y_inicial
        self.posicion_tablero = self.posicion_tablero_inicial


class LoboHorizontal(QObject):
    senal_colision = pyqtSignal()
    senal_morir_lobo = pyqtSignal(int)
    senal_cambiar_tiempo = pyqtSignal(int, float)

    def __init__(self, x: int, y: int, id: int, velocidad: float, senal_mover: pyqtSignal,
                 tablero: list[list], posicion_tablero: tuple, tipo: str) -> None:
        super().__init__()
        self.x = x
        self.y = y
        self.id = id
        self.tablero = tablero
        self.posicion_tablero = posicion_tablero
        self.senal_mover = senal_mover
        self.tipo = tipo
        self.pausa: bool = False
        self.velocidad: float = velocidad
        self.tiempo_movimiento = int((1/self.velocidad)*1000)
        self.senal_cambiar_tiempo.emit(self.id,self.velocidad)
        self.en_movimiento: bool = False
        self.direccion: str = 'derecha'
        self.key: str = 'D'
        self.reducciones=0
        self.guardar_posicion_inicial()
        self.definir_timer_movimiento()
        self.mover()

    def guardar_posicion_inicial(self) -> None:
        '''Método encargado de setear valores iniciales'''
        self.x_inicial = self.x
        self.y_inicial = self.y
        self.posicion_tablero_inicial = self.posicion_tablero

    def definir_timer_movimiento(self) -> None:
        '''Método encargado de crear timer que termina el movimiento entre casillas'''
        self.timer_movimiento = QTimer(self)
        self.timer_movimiento.setInterval(self.tiempo_movimiento)
        self.timer_movimiento.timeout.connect(self.ejecutar_movimiento)

    def ejecutar_movimiento(self) -> None:
        '''Método encargado de que se realice correctamente el movimiento'''
        i, j = self.posicion_tablero
        if self.direccion == 'izquierda':
            posicion_nueva = (i, j-1)
        elif self.direccion == 'derecha':
            posicion_nueva = (i, j+1)

        validacion = self.validar_movimiento(posicion_nueva)
        if validacion:
            i_nuevo, j_nuevo = posicion_nueva
            self.tablero[i][j] = '-'
            self.tablero[i_nuevo][j_nuevo] = 'LH'
            self.posicion_tablero = (i_nuevo, j_nuevo)
            self.cambiar_posicion(self.direccion)
            self.senal_mover.emit(self.id, (self.x, self.y), self.key)
        else:
            if self.direccion == 'derecha':
                self.direccion = 'izquierda'
                self.key = 'A'
            elif self.direccion == 'izquierda':
                self.direccion = 'derecha'
                self.key = 'D'

    def mover(self) -> None:
        '''Método encargado de dar inicio al timer movimiento'''
        self.timer_movimiento.start()

    def validar_movimiento(self, posicion_nueva) -> bool:
        ''' Método encargado de comprobar si el movimiento es 
            válido y revisar si existe colisión'''
        i_nuevo, j_nuevo = posicion_nueva
        if self.tablero[i_nuevo][j_nuevo] == 'C':
            self.senal_colision.emit()
        elif self.tablero[i_nuevo][j_nuevo] == '-':
            return True
        elif self.tablero[i_nuevo][j_nuevo] == 'BM':
            self.morir()
        elif self.tablero[i_nuevo][j_nuevo] == 'BC':
            self.reducir_velocidad()
            return True

    def morir(self) -> None:
        i, j = self.posicion_tablero
        self.tablero[i][j] = '-'
        self.pausar_movimiento()
        self.senal_morir_lobo.emit(self.id)

    def reducir_velocidad(self) -> None:
        if self.reducciones<1:
            self.velocidad = self.velocidad*0.75
            self.tiempo_movimiento = int((1/self.velocidad)*1000)
            self.senal_cambiar_tiempo.emit(self.id, self.velocidad)
            self.timer_movimiento.stop()
            self.timer_movimiento.setInterval(self.tiempo_movimiento)
            self.timer_movimiento.start()
            self.reducciones+=1

    def cambiar_posicion(self, direccion) -> None:
        '''Método encargado se modificar la posición de ConejoChico según dirección'''
        if direccion == 'izquierda':
            self.x -= 50
        elif direccion == 'derecha':
            self.x += 50

    def pausar_movimiento(self) -> None:
        '''Método encargado de pausar el timer de movimiento y que Lobo no se pueda mover'''
        if not self.pausa:
            self.pausa = True
            if self.timer_movimiento.isActive():
                self.timer_movimiento.stop()
        else:
            self.pausa = False
            self.timer_movimiento.start()

    def renaudar_movimiento(self) -> None:
        '''Método encargado de permitir que Lobo se mueva y restablecer timer'''
        if self.pausa:
            self.pausa = False
            if not self.timer_movimiento.isActive():
                self.timer_movimiento.start()

    def establecer_condiciones_iniciales(self) -> None:
        '''Método encargado de cambiar los valores a los iniciales guardados'''
        self.x = self.x_inicial
        self.y = self.y_inicial
        self.posicion_tablero = self.posicion_tablero_inicial
