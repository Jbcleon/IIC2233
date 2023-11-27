
from PyQt6.QtCore import QObject, QTimer, pyqtSignal
from backend.funciones_backend import validar_direccion, calcular_movimientos
from parametros import (ENEMIGOS_CONEJO, VELOCIDAD_CONEJO, TIEMPO_MOVIMIENTO_CONEJO,
                        TIPO_BOMBAS, ANCHO_LABERINTO, LARGO_LABERINTO)

class ConejoChico(QObject):
    senal_sprite_principal = pyqtSignal()
    senal_colision = pyqtSignal()
    senal_pasar_nivel = pyqtSignal()

    def __init__(self, x: int, y: int, id: int, senal_mover: pyqtSignal,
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
        self.velocidad: int = VELOCIDAD_CONEJO
        self.tiempo_movimiento: int = TIEMPO_MOVIMIENTO_CONEJO
        self.en_movimiento: bool = False
        self.direccion: str = None
        self.key: str = None
        self.definir_timer_movimiento()
        self.guardar_posicion_inicial()

    def guardar_posicion_inicial(self) -> None:
        '''Método encargado de setear valores iniciales'''
        self.calcular_posicion_entrada()
        self.x_inicial = self.x-self.x_entrada
        self.y_inicial = self.y-self.y_entrada
        self.posicion_tablero_inicial = (self.i_entrada, self.j_entrada)

    def definir_timer_movimiento(self) -> None:
        '''Método encargado de crear timer que determina el movimiento entre casillas'''
        self.timer_movimiento = QTimer(self)
        self.timer_movimiento.setInterval(TIEMPO_MOVIMIENTO_CONEJO)
        self.timer_movimiento.timeout.connect(self.ejecutar_movimiento)

    def ejecutar_movimiento(self) -> None:
        '''Método encargado de que se realice correctamente el movimiento'''
        if self.en_movimiento:
            if self.repeticion_actual >= self.numero_movimientos:
                self.timer_movimiento.stop()
                self.en_movimiento = False
                self.senal_mover.emit(self.id, (self.x, self.y), self.key)
                self.senal_sprite_principal.emit()
                return
            else:
                i, j = self.posicion_tablero
                if self.direccion == 'arriba':
                    posicion_nueva = (i-1, j)
                elif self.direccion == 'izquierda':
                    posicion_nueva = (i, j-1)
                elif self.direccion == 'abajo':
                    posicion_nueva = (i+1, j)
                elif self.direccion == 'derecha':
                    posicion_nueva = (i, j+1)
            validacion = self.validar_movimiento(posicion_nueva)
            if validacion:
                self.en_movimiento = True
                i_nuevo, j_nuevo = posicion_nueva
                self.repeticion_actual += 1
                if self.tablero[i][j] != 'E':
                    self.tablero[i][j] = '-'
                self.tablero[i_nuevo][j_nuevo] = 'C'
                self.posicion_tablero = (i_nuevo, j_nuevo)
                self.cambiar_posicion(self.direccion)
                self.senal_mover.emit(self.id, (self.x, self.y), self.key)
            else:
                self.en_movimiento = False

            '''El siguiente string printea por cada movimiendo de conejochico el tablero'''
            '''os.system('clear' if os.name == 'posix' else 'cls')
            for fila in self.tablero:
                print(fila)'''

    def mover(self, key) -> None:
        ''' Método encargado de determinar cuantas posiciones se debe mover 
            ConejoChico según la direccion que brinda la tecla presionada'''
        self.repeticion_actual = 0
        if not self.pausa:
            validar = validar_direccion(
                self.tablero, key, self.posicion_tablero)
            if validar:
                if not self.en_movimiento:
                    self.en_movimiento = True
                    if key == 'W':
                        self.key = 'W'
                        self.direccion = 'arriba'
                        self.numero_movimientos = calcular_movimientos(
                            self.tablero, self.posicion_tablero, self.direccion)
                    elif key == 'A':
                        self.key = 'A'
                        self.direccion = 'izquierda'
                        self.numero_movimientos = calcular_movimientos(
                            self.tablero, self.posicion_tablero, self.direccion)
                    elif key == 'S':
                        self.key = 'S'
                        self.direccion = 'abajo'
                        self.numero_movimientos = calcular_movimientos(
                            self.tablero, self.posicion_tablero, self.direccion)
                    elif key == 'D':
                        self.key = 'D'
                        self.direccion = 'derecha'
                        self.numero_movimientos = calcular_movimientos(
                            self.tablero, self.posicion_tablero, self.direccion)
                    self.timer_movimiento.start()

    def validar_movimiento(self, posicion_nueva) -> bool:
        ''' Método encargado de comprobar si el movimiento de ConejoChico es válido
            y encargado de avisar si se produjo una colisión o se llegó a la salida
            o si esta sobre una bomba'''
        i_nuevo, j_nuevo = posicion_nueva
        if self.tablero[i_nuevo][j_nuevo] in ENEMIGOS_CONEJO:
            self.senal_colision.emit()
        elif self.tablero[i_nuevo][j_nuevo] == 'E':
            return False
        elif self.tablero[i_nuevo][j_nuevo] == 'S':
            self.senal_pasar_nivel.emit()
        elif self.tablero[i_nuevo][j_nuevo] in TIPO_BOMBAS:
            return True
        elif self.tablero[i_nuevo][j_nuevo] == '-' or self.tablero[i_nuevo][j_nuevo] == 'C':
            return True

    def cambiar_posicion(self, direccion) -> None:
        '''Método encargado se modificar la posición de ConejoChico según dirección'''
        if direccion == 'arriba':
            self.y -= 50
        elif direccion == 'izquierda':
            self.x -= 50
        elif direccion == 'abajo':
            self.y += 50
        elif direccion == 'derecha':
            self.x += 50

    def pausar_movimiento(self) -> None:
        ''' Método encargado de pausar el timer de movimiento
            y que ConejoChico no se pueda mover'''
        if not self.pausa:
            self.pausa = True
            self.en_movimiento = False
            self.senal_sprite_principal.emit()
            if self.timer_movimiento.isActive():
                self.timer_movimiento.stop()
        else:
            self.pausa = False

    def renaudar_movimiento(self) -> None:
        ''' Método encargado de permitir que se pueda mover 
            ConejoChico y reestablecer el timer'''
        if self.pausa:
            self.pausa = False
            if not self.timer_movimiento.isActive():
                self.timer_movimiento.start()

    def calcular_posicion_entrada(self) -> None:
        '''Método encargado de setear la posición entrada del tablero'''
        for fila in range(ANCHO_LABERINTO):
            for columna in range(LARGO_LABERINTO):
                elemento = self.tablero[fila][columna]
                if elemento == 'E':
                    self.i_entrada = fila
                    self.j_entrada = columna
                    self.x_entrada = fila*50
                    self.y_entrada = columna*50
                    break

    def establecer_condiciones_iniciales(self) -> None:
        '''Método encargado de cambiar los valores a los iniciales guardados'''
        self.x = self.x_inicial
        self.y = self.y_inicial
        self.posicion_tablero = self.posicion_tablero_inicial
