from backend.backend_conejochico import ConejoChico
from backend.backend_elementos import (Canon, BombaManzana, BombaCongelacion)
from backend.backend_zanahorias import ZanahoriaHorizontal, ZanahoriaVertical
from backend.backend_lobos import LoboHorizontal, LoboVertical
from PyQt6.QtCore import pyqtSignal, QObject
from parametros import (
    TIPO_CANONES,
    TIPO_ZANAHORIAS,
    VELOCIDAD_LOBO_1,
    VELOCIDAD_LOBO_2,
    VELOCIDAD_LOBO_3,
    TIPO_LOBOS
)


def instanciar_elemento(nivel: int, id_elemento: int, i: int, j: int, tablero: list[list],
                        senal_mover: pyqtSignal, tipo: str, senal_mostrar_zanahoria: pyqtSignal,
                        senal_ocultar_zanahoria: pyqtSignal) -> QObject:
    if nivel == 1:
        velocidad_lobos = VELOCIDAD_LOBO_1
    elif nivel == 2:
        velocidad_lobos = VELOCIDAD_LOBO_2
    elif nivel == 3:
        velocidad_lobos = VELOCIDAD_LOBO_3
    posicion_tablero = (i, j)
    if tipo == 'C':
        x = i*50+13
        y = j*50+13
        conejo = ConejoChico(x, y, 0, senal_mover,
                             tablero, posicion_tablero, tipo)
        return conejo

    elif tipo in TIPO_LOBOS:
        x = (j)*50+13
        y = (i)*50+13
        if tipo == 'LV':

            velocidad = velocidad_lobos
            lobo = LoboVertical(
                x, y, id_elemento, velocidad, senal_mover, tablero, posicion_tablero, tipo)
            return lobo

        elif tipo == 'LH':
            velocidad = velocidad_lobos
            lobo = LoboHorizontal(
                x, y, id_elemento, velocidad, senal_mover, tablero, posicion_tablero, tipo)
            return lobo

    elif tipo in TIPO_CANONES:
        x = (j)*50+15
        y = (i)*50+15
        canon = Canon(
            x, y, id_elemento, tipo, tablero, posicion_tablero)
        return canon

    elif tipo in TIPO_ZANAHORIAS:
        x = (j)*50+15
        y = (i)*50+15
        if tipo == 'ZU':
            posicion_tablero = (i, j)
            direccion = 'arriba'
            zanahoria = ZanahoriaVertical(
                x, y, id_elemento, tablero, posicion_tablero, senal_mover,
                direccion, tipo, senal_mostrar_zanahoria, senal_ocultar_zanahoria)

        elif tipo == 'ZD':
            posicion_tablero = (i, j)
            direccion = 'abajo'
            zanahoria = ZanahoriaVertical(
                x, y, id_elemento, tablero, posicion_tablero, senal_mover, direccion,
                tipo, senal_mostrar_zanahoria, senal_ocultar_zanahoria)

        elif tipo == 'ZL':
            posicion_tablero = (i, j)
            direccion = 'izquierda'
            zanahoria = ZanahoriaHorizontal(
                x, y, id_elemento, tablero, posicion_tablero, senal_mover, direccion,
                tipo, senal_mostrar_zanahoria, senal_ocultar_zanahoria)

        elif tipo == 'ZR':
            posicion_tablero = (i, j)
            direccion = 'derecha'
            zanahoria = ZanahoriaHorizontal(
                x, y, id_elemento, tablero, posicion_tablero, senal_mover, direccion,
                tipo, senal_mostrar_zanahoria, senal_ocultar_zanahoria)
        return zanahoria

    elif tipo == 'BM':
        x = (j)*50+15
        y = (i)*50+15
        bomba = BombaManzana(
            x, y, id_elemento, tablero, posicion_tablero, tipo)
        return bomba

    elif tipo == 'BC':
        x = (j)*50+15
        y = (i)*50+15
        bomba = BombaCongelacion(
            x, y, id_elemento, tablero, posicion_tablero, tipo)
        return bomba
