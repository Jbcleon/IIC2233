from PyQt6.QtCore import QObject, QTimer, pyqtSignal
from parametros import VELOCIDAD_ZANAHORIA,TIPO_BOMBAS
from backend.funciones_backend import calcular_movimientos


class ZanahoriaVertical(QObject):
    senal_colision = pyqtSignal()

    def __init__(self, x: int, y: int, id: int, tablero: list[list], posicion_tablero: tuple,
                 senal_mover: pyqtSignal, direccion: str, tipo_zanahoria: str,
                 senal_mostrar_zanahoria: pyqtSignal, senal_ocultar_zanahoria: pyqtSignal) -> None:
        super().__init__()
        self.x = x
        self.y = y
        self.id = id
        self.tablero = tablero
        self.posicion_tablero = posicion_tablero
        self.direccion = direccion
        self.posicion_inicial_fija_tablero = posicion_tablero
        self.x_fijo = x
        self.y_fijo = y
        self.tipo = tipo_zanahoria
        self.senal_mover = senal_mover
        self.senal_mostrar_zanahoria = senal_mostrar_zanahoria
        self.senal_ocultar_zanahoria = senal_ocultar_zanahoria
        self.pausa: bool = False
        self.velocidad: float = VELOCIDAD_ZANAHORIA
        self.tiempo_movimiento: int = int((1/self.velocidad)*1000)
        self.en_movimiento: bool = False
        if self.direccion == 'arriba':
            self.key = 'W'
        elif self.direccion == 'abajo':
            self.key = 'S'
        self.guardar_posicion_inicial()
        self.definir_timer_movimiento()
        self.definir_timer_intervalo_movimineto()
        self.timer_intervalo.start()

    def guardar_posicion_inicial(self) -> None:
        '''Método encargado de setear valores iniciales'''
        self.x_inicial = self.x
        self.y_inicial = self.y
        self.posicion_tablero_inicial = self.posicion_tablero

    def definir_timer_intervalo_movimineto(self) -> None:
        '''Método encargado de crear timer que determina cada cuanto se lanza la zanahorias'''
        self.timer_intervalo = QTimer(self)
        self.timer_intervalo.setInterval(1500)
        self.timer_intervalo.timeout.connect(self.mover)

    def definir_timer_movimiento(self):
        '''Método encargado de crear timer que determina el tiempo de movimiento entre casillas'''
        self.timer_movimiento = QTimer(self)
        self.timer_movimiento.setInterval(self.tiempo_movimiento)
        self.timer_movimiento.timeout.connect(self.ejecutar_movimiento)

    def ejecutar_movimiento(self) -> None:
        '''Método encargado de que se realice correctamente el movimiento'''
        if self.repeticion_actual >= self.numero_movimientos:
            i, j = self.posicion_tablero
            self.timer_movimiento.stop()
            self.senal_ocultar_zanahoria.emit(self.id)
            self.tablero[i][j] = '-'
            self.reestablecer_posicion_tablero()
            return
        else:
            i, j = self.posicion_tablero
            if self.direccion == 'arriba':
                posicion_nueva = (i-1, j)
            elif self.direccion == 'abajo':
                posicion_nueva = (i+1, j)
            i_nuevo, j_nuevo = posicion_nueva
            validacion = self.validar_movimiento(posicion_nueva)
            if validacion:
                self.repeticion_actual += 1
                self.senal_mostrar_zanahoria.emit(self.id, self.x, self.y)
                self.tablero[i][j] = '-'
                self.tablero[i_nuevo][j_nuevo] = self.tipo
                self.posicion_tablero = (i_nuevo, j_nuevo)
                self.cambiar_posicion(self.direccion)
                self.senal_mover.emit(self.id, (self.x, self.y), self.key)
                return

    def mover(self) -> None:
        ''' Método encargado de determinar cuantas posiciones se debe mover 
            la zanahoria y encargado del comportamiento al ocurrir una colision
        '''
        self.repeticion_actual = 0
        i, j = self.posicion_tablero
        if self.tablero[i][j] == self.tipo:
            self.numero_movimientos = calcular_movimientos(
                self.tablero, self.posicion_tablero, self.direccion)
            self.timer_movimiento.start()
        elif self.tablero[i][j] == '-':
            self.tablero[i][j] = self.tipo
            self.numero_movimientos = calcular_movimientos(
                self.tablero, self.posicion_tablero, self.direccion)
            self.timer_movimiento.start()
        elif self.tablero[i][j] == 'C':
            self.senal_mover.emit(self.id, (self.x, self.y), self.key)
            self.senal_mostrar_zanahoria.emit(self.id, self.x, self.y)
            self.senal_colision.emit()

    def validar_movimiento(self, posicion_nueva) -> bool:
        '''Método encargado de revisar si un movimiento es válido y avisar en caso de colisión'''
        i_nuevo, j_nuevo = posicion_nueva
        if self.tablero[i_nuevo][j_nuevo] == 'C':
            self.senal_colision.emit()
        elif self.tablero[i_nuevo][j_nuevo] == '-':
            return True
        elif self.tablero[i_nuevo][j_nuevo] in TIPO_BOMBAS:
            return True

    def cambiar_posicion(self, direccion) -> None:
        '''Método encargado de cambiar posicion según la dirección'''
        if direccion == 'arriba':
            self.y -= 50
        elif direccion == 'abajo':
            self.y += 50

    def reestablecer_posicion_tablero(self) -> None:
        '''Método encargado de devolver zanahoria a su posicion inicial'''
        self.x = self.x_fijo
        self.y = self.y_fijo
        self.posicion_tablero = self.posicion_inicial_fija_tablero

    def pausar_movimiento(self) -> None:
        '''Método encargado de pausar los timers'''
        if not self.pausa:
            self.pausa = True
            if self.timer_intervalo.isActive():
                self.timer_intervalo.stop()
            if self.timer_movimiento.isActive():
                self.timer_movimiento.stop()
        else:
            self.pausa = False
            self.timer_intervalo.start()

    def renaudar_movimiento(self) -> None:
        '''Método encargado de reiniciar timer que produce movimiento'''
        if self.pausa:
            self.pausa = False
            if not self.timer_intervalo.isActive():
                self.timer_intervalo.start()

    def establecer_condiciones_iniciales(self):
        '''Método encargado de cambiar los valores a los iniciales guardados'''
        self.x = self.x_inicial
        self.y = self.y_inicial
        self.posicion_tablero = self.posicion_tablero_inicial


class ZanahoriaHorizontal(QObject):
    senal_colision = pyqtSignal()

    def __init__(self, x: int, y: int, id: int, tablero: list[list], posicion_tablero: tuple,
                 senal_mover: pyqtSignal, direccion: str, tipo_zanahoria: str,
                 senal_mostrar_zanahoria: pyqtSignal, senal_ocultar_zanahoria: pyqtSignal) -> None:
        super().__init__()
        self.x = x
        self.y = y
        self.id = id
        self.tablero = tablero
        self.posicion_tablero = posicion_tablero
        self.direccion = direccion
        self.posicion_inicial_fija_tablero = posicion_tablero
        self.x_fijo = x
        self.y_fijo = y
        self.tipo = tipo_zanahoria
        self.senal_mover = senal_mover
        self.senal_mostrar_zanahoria = senal_mostrar_zanahoria
        self.senal_ocultar_zanahoria = senal_ocultar_zanahoria
        self.pausa: bool = False
        self.velocidad: float = VELOCIDAD_ZANAHORIA
        self.tiempo_movimiento: int = int((1/self.velocidad)*1000)
        self.en_movimiento: bool = False
        if self.direccion == 'derecha':
            self.key: str = 'D'
        elif self.direccion == 'izquierda':
            self.key: str = 'A'
        self.guardar_posicion_inicial()
        self.definir_timer_movimiento()
        self.definir_timer_intervalo_movimineto()
        self.timer_intervalo.start()

    def guardar_posicion_inicial(self) -> None:
        '''Método encargado de setear valores iniciales'''
        self.x_inicial = self.x
        self.y_inicial = self.y
        self.posicion_tablero_inicial = self.posicion_tablero

    def definir_timer_intervalo_movimineto(self):
        '''Método encargado de crear timer que determina cada cuanto se lanza la zanahorias'''
        self.timer_intervalo = QTimer(self)
        self.timer_intervalo.setInterval(1500)
        self.timer_intervalo.timeout.connect(self.mover)

    def definir_timer_movimiento(self):
        '''Método encargado de crear timer que determina el tiempo de movimiento entre casillas'''
        self.timer_movimiento = QTimer(self)
        self.timer_movimiento.setInterval(self.tiempo_movimiento)
        self.timer_movimiento.timeout.connect(self.ejecutar_movimiento)

    def ejecutar_movimiento(self):
        '''Método encargado de que se realice correctamente el movimiento'''
        if self.repeticion_actual >= self.numero_movimientos:
            i, j = self.posicion_tablero
            self.timer_movimiento.stop()
            self.senal_ocultar_zanahoria.emit(self.id)
            self.tablero[i][j] = '-'
            self.reestablecer_posicion_tablero()
            return
        else:
            i, j = self.posicion_tablero
            if self.direccion == 'izquierda':
                posicion_nueva = (i, j-1)
            elif self.direccion == 'derecha':
                posicion_nueva = (i, j+1)
            i_nuevo, j_nuevo = posicion_nueva
            validacion = self.validar_movimiento(posicion_nueva)
            if validacion:
                self.repeticion_actual += 1
                self.senal_mostrar_zanahoria.emit(self.id, self.x, self.y)
                self.tablero[i][j] = '-'
                self.tablero[i_nuevo][j_nuevo] = self.tipo
                self.posicion_tablero = (i_nuevo, j_nuevo)
                self.cambiar_posicion(self.direccion)
                self.senal_mover.emit(self.id, (self.x, self.y), self.key)
                return

    def mover(self):
        ''' Método encargado de determinar cuantas posiciones se debe mover 
            la zanahoria y encargado del comportamiento al ocurrir una colision
        '''
        self.repeticion_actual = 0
        i, j = self.posicion_tablero
        elemento = self.tablero[i][j]
        if elemento == self.tipo:
            self.numero_movimientos = calcular_movimientos(
                self.tablero, self.posicion_tablero, self.direccion)
            self.timer_movimiento.start()
        elif elemento == '-':
            self.tablero[i][j] = self.tipo
            self.numero_movimientos = calcular_movimientos(
                self.tablero, self.posicion_tablero, self.direccion)
            self.timer_movimiento.start()
        elif elemento == 'C':
            self.senal_mover.emit(self.id, (self.x, self.y), self.key)
            self.senal_mostrar_zanahoria.emit(self.id, self.x, self.y)
            self.senal_colision.emit()

    def validar_movimiento(self, posicion_nueva):
        '''Método encargado de revisar si un movimiento es válido y avisar en caso de colisión'''
        i_nuevo, j_nuevo = posicion_nueva
        if self.tablero[i_nuevo][j_nuevo] == 'C':
            self.senal_colision.emit()
        elif self.tablero[i_nuevo][j_nuevo] == '-':
            return True
        elif self.tablero[i_nuevo][j_nuevo] in TIPO_BOMBAS:
            return True

    def cambiar_posicion(self, direccion):
        '''Método encargado de cambiar posicion según la dirección'''
        if direccion == 'izquierda':
            self.x -= 50
        elif direccion == 'derecha':
            self.x += 50

    def reestablecer_posicion_tablero(self):
        '''Método encargado de devolver zanahoria a su posicion inicial'''
        self.x = self.x_fijo
        self.y = self.y_fijo
        self.posicion_tablero = self.posicion_inicial_fija_tablero

    def pausar_movimiento(self):
        '''Método encargado de pausar los timers'''
        if not self.pausa:
            self.pausa = True
            if self.timer_intervalo.isActive():
                self.timer_intervalo.stop()
            if self.timer_movimiento.isActive():
                self.timer_movimiento.stop()
        else:
            self.pausa = False
            self.timer_intervalo.start()

    def renaudar_movimiento(self):
        '''Método encargado de reiniciar timer que produce movimiento'''
        if self.pausa:
            self.pausa = False
            if not self.timer_intervalo.isActive():
                self.timer_intervalo.start()

    def establecer_condiciones_iniciales(self):
        '''Método encargado de cambiar los valores a los iniciales guardados'''
        self.x = self.x_inicial
        self.y = self.y_inicial
        self.posicion_tablero = self.posicion_tablero_inicial
