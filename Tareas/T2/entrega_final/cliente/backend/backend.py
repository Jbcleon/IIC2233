from PyQt6.QtCore import QObject, pyqtSignal, QTimer
from parametros import (TABLERO_1, TABLERO_2, TABLERO_3, ANCHO_LABERINTO, LARGO_LABERINTO,
                        PONDERADOR_LABERINTO_1, PONDERADOR_LABERINTO_2, PONDERADOR_LABERINTO_3,
                        DURACION_NIVEL_INICIAL, DURACION_NIVEL_2, DURACION_NIVEL_3,
                        TIPO_LOBOS, TIPO_CANONES, TIPO_ZANAHORIAS, ELEMENTOS_SIN_INSTANCIA,
                        ENEMIGOS_CONEJO, PUNTAJE_INF, TIPO_BOMBAS, PUNTAJE_LOBO, TIEMPO_BOMBA)
from backend.instanciar_elementos import instanciar_elemento
from backend.backend_conejochico import ConejoChico
from backend.funciones_backend import calcular_celdas,calcular_puntaje
from copy import deepcopy

class Juego(QObject):
    id_personajes_elementos = 1
    id_bombas = 0
    senal_cerrar_ventana = pyqtSignal()
    senal_abrir_juego = pyqtSignal()
    senal_aparecer_elemento_grilla = pyqtSignal(int, int, str)
    senal_mover = pyqtSignal(int, tuple, str)
    senal_aparecer_personaje = pyqtSignal(int, int, int, str)
    senal_actualizar_tiempo = pyqtSignal(int)
    senal_actualizar_vidas = pyqtSignal(int)
    senal_ocultar_label = pyqtSignal()
    senal_ocultar_zanahoria = pyqtSignal(int)
    senal_mostrar_zanahoria = pyqtSignal(int, int, int)
    senal_definir_sprite_principal = pyqtSignal()
    senal_mostrar_final = pyqtSignal(str, str, float)
    senal_reproducir_audio_derrota = pyqtSignal()
    senal_reproducir_audio_victoria = pyqtSignal()
    senal_eliminar_elementos = pyqtSignal()
    senal_eliminar_elementos_cheatcode = pyqtSignal(list)
    senal_pasar_nivel = pyqtSignal(str, int, int, float, float)
    senal_avisar_derrota = pyqtSignal(str)
    senal_guardar_item = pyqtSignal(str)
    senal_eliminar_elemento = pyqtSignal(int)
    senal_permitir_uso_item = pyqtSignal()
    senal_casilla_invalida = pyqtSignal()
    senal_aparecer_explosion = pyqtSignal(tuple, str, int)
    senal_cambiar_tiempo_lobo = pyqtSignal(int, float)
    senal_eliminar_bombas=pyqtSignal()

    def __init__(self, nombre_usuario, nivel, vidas, puntaje) -> None:
        super().__init__()
        self.usuario = nombre_usuario
        self._nivel = nivel
        self._vidas = vidas
        self.puntaje_acumulado = puntaje
        self.pausa: bool = False
        self.estado_final: str = None
        self.elementos_con_movimiento: dict = {}
        self.canones: dict = {}
        self.bombas: dict = {}
        self.vidas_tiempo_infinitas: bool = False
        self.guardando = False
        self.definir_datos()
        self.guardar_datos_iniciales()
        self.lobos_eliminados = 0
        self.posicionando = False
        self.terminado=False

    def definir_datos(self) -> None:
        if self._nivel == 1:
            self.ponderador = PONDERADOR_LABERINTO_1
            self.tablero = TABLERO_1
            self._tiempo_nivel = DURACION_NIVEL_INICIAL
        elif self._nivel == 2:
            self.ponderador = PONDERADOR_LABERINTO_2
            self.tablero = TABLERO_2
            self._tiempo_nivel = DURACION_NIVEL_2
        elif self._nivel == 3:
            self.ponderador = PONDERADOR_LABERINTO_3
            self.tablero = TABLERO_3
            self._tiempo_nivel = DURACION_NIVEL_3

    def guardar_datos_iniciales(self) -> None:
        self.tablero_inicial = deepcopy(self.tablero)
        self.tiempo_inicial = deepcopy(self._tiempo_nivel)

    def iniciar_juego(self) -> None:
        self.crear_laberinto(self.tablero)
        self.crear_zanahorias()
        self.instanciar_elementos()
        self.aparecer_elementos()
        self.crear_timer()
        self.definir_tiempo_nivel()
        self.definir_vidas_ventana()
        self.senal_cerrar_ventana.emit()
        self.senal_abrir_juego.emit()
        self.timer_tiempo.start()

    def crear_laberinto(self, tablero) -> None:
        for i in range(ANCHO_LABERINTO):
            for j in range(LARGO_LABERINTO):
                elemento = tablero[i][j]
                if elemento == 'P':
                    self.senal_aparecer_elemento_grilla.emit(i, j, 'Pared')
                else:
                    self.senal_aparecer_elemento_grilla.emit(i, j, 'Fondo')

    def crear_zanahorias(self) -> None:
        for i in range(ANCHO_LABERINTO):
            for j in range(LARGO_LABERINTO):
                elemento = self.tablero[i][j]
                if elemento in TIPO_CANONES:
                    if elemento == 'CU':
                        self.tablero[i-1][j] = 'ZU'
                    elif elemento == 'CD':
                        self.tablero[i+1][j] = 'ZD'
                    elif elemento == 'CL':
                        self.tablero[i][j-1] = 'ZL'
                    elif elemento == 'CR':
                        self.tablero[i][j+1] = 'ZR'

    def instanciar_elementos(self) -> None:
        for i in range(ANCHO_LABERINTO):
            for j in range(LARGO_LABERINTO):
                elemento = self.tablero[i][j]
                if elemento not in ELEMENTOS_SIN_INSTANCIA:
                    instancia = instanciar_elemento(
                        self.nivel, Juego.id_personajes_elementos, i, j, self.tablero,
                        self.senal_mover, elemento, self.senal_mostrar_zanahoria,
                        self.senal_ocultar_zanahoria)
                    Juego.id_personajes_elementos += 1
                    if elemento == 'C':
                        instancia.senal_sprite_principal.connect(
                            self.sprite_principal_conejo)
                        instancia.senal_pasar_nivel.connect(
                            self.pasar_nivel)
                        instancia.senal_colision.connect(self.colision)
                        self.elementos_con_movimiento[instancia.id] = instancia
                    elif elemento in TIPO_LOBOS:
                        instancia.senal_colision.connect(self.colision)
                        instancia.senal_morir_lobo.connect(self.muerte_lobo)
                        instancia.senal_cambiar_tiempo.connect(self.lobo_realentizado)
                        self.elementos_con_movimiento[instancia.id] = instancia
                    elif elemento in TIPO_ZANAHORIAS:
                        instancia.senal_colision.connect(self.colision)
                        self.elementos_con_movimiento[instancia.id] = instancia
                    elif elemento in TIPO_BOMBAS:
                        self.bombas[instancia.id] = instancia
                    else:
                        self.canones[instancia.id] = instancia

    def aparecer_elementos(self) -> None:
        for elemento in self.canones.values():
            self.senal_aparecer_personaje.emit(
                elemento.id, elemento.x, elemento.y, elemento.tipo)

        for elemento in self.bombas.values():
            self.senal_aparecer_personaje.emit(
                elemento.id, elemento.x, elemento.y, elemento.tipo)

        for elemento in self.elementos_con_movimiento.values():
            self.senal_aparecer_personaje.emit(
                elemento.id, elemento.x, elemento.y, elemento.tipo)

    def mover_conejo(self, key) -> None:
        conejo: ConejoChico = self.elementos_con_movimiento[0]
        conejo.mover(key)

    def sprite_principal_conejo(self) -> None:
        self.senal_definir_sprite_principal.emit()

    def crear_timer(self) -> None:
        self.timer_tiempo = QTimer(self)
        self.timer_tiempo.setInterval(1000)
        self.timer_tiempo.timeout.connect(self.actualizar_tiempo_nivel)

    @property
    def tiempo_nivel(self) -> int:
        return self._tiempo_nivel

    @tiempo_nivel.setter
    def tiempo_nivel(self, valor: int) -> None:
        if valor < 0:
            self.vidas -= 1
        else:
            self._tiempo_nivel = valor

    def definir_tiempo_nivel(self) -> None:
        self._tiempo_nivel = self.tiempo_inicial
        self.senal_actualizar_tiempo.emit(self.tiempo_inicial)

    def actualizar_tiempo_nivel(self) -> None:
        if not self.vidas_tiempo_infinitas:
            self.tiempo_nivel -= 1
            self.senal_actualizar_tiempo.emit(self.tiempo_nivel)

    @property
    def vidas(self) -> int:
        return self._vidas

    @vidas.setter
    def vidas(self, valor) -> None:
        if valor == 0:
            self.estado_final = 'Derrota'
            self.terminar_juego()
        else:
            self._vidas = valor
            self.definir_vidas_ventana()
            self.reiniciar_nivel()

    def definir_vidas_ventana(self) -> None:
        self.senal_actualizar_vidas.emit(self.vidas)

    @property
    def nivel(self) -> int:
        return self._nivel

    @nivel.setter
    def nivel(self, valor) -> None:
        if valor > 3:
            self.estado_final = 'Victoria'
            self.terminar_juego()
        else:
            self._nivel = valor

    def pausar_juego(self) -> None:
        lista_elementos_en_movimiento = self.elementos_con_movimiento.values()
        if not self.pausa:
            self.pausa = True
            if self.timer_tiempo.isActive():
                self.timer_tiempo.stop()
        else:
            self.pausa = False
            self.timer_tiempo.start()
        for elemento in lista_elementos_en_movimiento:
            elemento.pausar_movimiento()

    def renaudar_juego(self) -> None:
        if self.pausa:
            self.pausa = False
            for elemento in self.elementos_con_movimiento.values():
                elemento.renaudar_movimiento()

    def reiniciar_nivel(self) -> None:
        self.pausar_juego()
        self.timer_tiempo.stop()
        self.tablero = deepcopy(self.tablero_inicial)
        self.crear_zanahorias()
        self.definir_tiempo_nivel()
        self.senal_ocultar_label.emit()
        for elemento in self.elementos_con_movimiento.values():
            elemento.tablero = self.tablero
            elemento.establecer_condiciones_iniciales()
        for elemento in self.canones.values():
            elemento.tablero = self.tablero
            elemento.establecer_condiciones_iniciales()
        for elemento in self.bombas.values():
            elemento.tablero = self.tablero
            elemento.establecer_condiciones_iniciales()
        self.aparecer_elementos()
        self.renaudar_juego()
        self.timer_tiempo.start()

    def pasar_nivel(self) -> None:
        self.timer_tiempo.stop()
        if not self.vidas_tiempo_infinitas:
            self.puntaje_nivel = calcular_puntaje(self.tiempo_nivel,self.vidas,
                                                      self.lobos_eliminados,PUNTAJE_LOBO)
        else:
            self.puntaje_nivel = PUNTAJE_INF
        self.puntaje_acumulado += self.puntaje_nivel
        self.puntaje_acumulado = round(self.puntaje_acumulado, 2)
        self.senal_pasar_nivel.emit(self.usuario, self._nivel, self._vidas,
                                    self.puntaje_nivel, self.puntaje_acumulado)
        self.nivel += 1
        self.elementos_con_movimiento.clear()
        self.canones.clear()
        self.bombas.clear()
        self.senal_eliminar_elementos.emit()
        self.senal_eliminar_bombas.emit()
        if self.nivel == 2:
            self.ponderador = PONDERADOR_LABERINTO_2
            self.tablero = TABLERO_2
            self._tiempo_nivel = DURACION_NIVEL_2
        elif self.nivel == 3:
            self.ponderador = PONDERADOR_LABERINTO_3
            self.tablero = TABLERO_3
            self._tiempo_nivel = DURACION_NIVEL_3
        self.puntaje_nivel=0
        self.lobos_eliminados=0
        self.guardar_datos_iniciales()
        self.crear_laberinto(self.tablero)
        self.crear_zanahorias()
        self.instanciar_elementos()
        self.aparecer_elementos()
        self.definir_tiempo_nivel()
        self.definir_vidas_ventana()
        self.vidas_tiempo_infinitas = False
        self.timer_tiempo.start()

    def colision(self) -> None:
        self.pausar_juego()
        if not self.vidas_tiempo_infinitas:
            self.vidas -= 1
        else:
            self.reiniciar_nivel()

    def terminar_juego(self) -> None:
        if not self.terminado:
            self.terminado=True
            self.timer_tiempo.stop()
            self.senal_mostrar_final.emit(
                self.estado_final, self.usuario, self.puntaje_acumulado)
            if self.estado_final == 'Derrota':
                self.senal_avisar_derrota.emit(self.usuario)
                self.senal_reproducir_audio_derrota.emit()
            else:
                self.senal_reproducir_audio_victoria.emit()

    def activar_cheatcode_enemigos(self) -> None:
        self.pausar_juego()
        ids_elementos_con_movimiento = self.elementos_con_movimiento.keys()
        self.senal_eliminar_elementos_cheatcode.emit(
            ids_elementos_con_movimiento)
        for id_elemento in ids_elementos_con_movimiento:
            if id_elemento != 0:
                self.elementos_con_movimiento[id_elemento].deleteLater()
        self.elementos_con_movimiento = {0: self.elementos_con_movimiento[0]}
        for i in range(ANCHO_LABERINTO):
            for j in range(LARGO_LABERINTO):
                elemento = self.tablero[i][j]
                if elemento in ENEMIGOS_CONEJO:
                    self.tablero[i][j] = '-'
        self.pausar_juego()

    def activar_cheatcode_vidas_tiempo(self) -> None:
        self.timer_tiempo.stop()
        self.vidas_tiempo_infinitas = True

    def recoger_item(self) -> None:
        if not self.guardando:
            self.guardando = True
            conejo: ConejoChico = self.elementos_con_movimiento[0]
            i_conejo, j_conejo = conejo.posicion_tablero
            self.key = None
            for key, bomba in self.bombas.items():
                i_bomba, j_bomba = bomba.posicion_tablero
                if i_bomba == i_conejo and j_bomba == j_conejo:
                    self.key = key
                    self.senal_guardar_item.emit(bomba.tipo)
                    self.senal_eliminar_elemento.emit(self.key)
            if self.key != None:
                del self.bombas[self.key]
                self.key = None
            self.guardando = False

    def usar_item(self, tipo) -> None:
        self.senal_permitir_uso_item.emit()
        self.usar_bomba = True
        self.tipo_bomba_a_usar = tipo

    def posicionar_bomba(self, posicion):
        if not self.posicionando:
            self.posicionando = True
            i, j = posicion
            if self.tablero[i][j] == '-':
                posiciones_bomba: list = calcular_celdas(self.tablero, (i, j))
                for posicion in posiciones_bomba:
                    i, j = posicion
                    self.senal_aparecer_explosion.emit(
                        posicion, self.tipo_bomba_a_usar, Juego.id_bombas)
                    Juego.id_bombas += 1
                    elemento = self.tablero[i][j]
                    if (elemento not in TIPO_BOMBAS and elemento not in TIPO_CANONES
                            and elemento not in TIPO_LOBOS and elemento not in TIPO_ZANAHORIAS
                            and elemento != 'C'):
                        self.tablero[i][j] = self.tipo_bomba_a_usar
                self.senal_permitir_uso_item.emit()
                self.timer_restablecer_sin_bombas()
            else:
                self.senal_casilla_invalida.emit()
        self.posicionando = False

    def muerte_lobo(self, id_elemento):
        self.senal_eliminar_elemento.emit(id_elemento)
        del self.elementos_con_movimiento[id_elemento]
        self.lobos_eliminados += 1

    def timer_restablecer_sin_bombas(self):
        QTimer.singleShot(1000*TIEMPO_BOMBA, self.limpiar_bombas_tablero)

    def limpiar_bombas_tablero(self):
        for i in range(ANCHO_LABERINTO):
            for j in range(LARGO_LABERINTO):
                if self.tablero[i][j] == self.tipo_bomba_a_usar:
                    self.tablero[i][j] = '-'

    def lobo_realentizado(self, id_elemento: int, velocidad: float)->None:
        self.senal_cambiar_tiempo_lobo.emit(id_elemento, velocidad)