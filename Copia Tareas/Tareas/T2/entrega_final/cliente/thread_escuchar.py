from PyQt6.QtCore import QThread, pyqtSignal
from mensaje import Mensaje
from funciones_cliente import desencriptar_mensaje, decodificar_mensaje
from pickle import loads


class ThreadEscuchar(QThread):
    senal_mensaje_servidor = pyqtSignal(Mensaje)
    senal_mensaje_cierre_servdior = pyqtSignal()

    def __init__(self, socket_cliente) -> None:
        super().__init__()
        self.socket_cliente = socket_cliente
        self.chunk_size = 2**16

    def run(self) -> None:
        ''' Se reescribe el método run para que escuche cada mensaje que sea 
            emitido desde el servidor decodificando,desencriptandolo y enviandolo
            a función que lo manejas'''
        while True:
            try:
                mensaje_codificado = []
                largo_mensaje_bytes = self.recibir_bytes(4)
                largo_mensaje_int = int.from_bytes(largo_mensaje_bytes, 'big')
                if largo_mensaje_int != 0:
                    mensaje_codificado.append(largo_mensaje_bytes)
                    if largo_mensaje_int % 36 == 0:
                        cantidad_elementos = (((largo_mensaje_int // 36)))*2
                    else:
                        cantidad_elementos = (((largo_mensaje_int // 36)+1))*2
                    while len(mensaje_codificado) < cantidad_elementos+1:
                        numero_bloque = self.recibir_bytes(4)
                        bloque = self.recibir_bytes(36)
                        mensaje_codificado.append(numero_bloque)
                        mensaje_codificado.append(bloque)
                    mensaje_decodificado = decodificar_mensaje(
                        mensaje_codificado)
                    mensaje_desencriptado = desencriptar_mensaje(
                        mensaje_decodificado)
                    mensaje_final = loads(mensaje_desencriptado)
                    self.senal_mensaje_servidor.emit(mensaje_final)
            except ConnectionError:
                self.senal_mensaje_cierre_servdior.emit()

    def recibir_bytes(self, cantidad: int) -> bytearray:
        '''Método que recibe bytes desde el servidor de una manera correcta'''
        bytes_leidos = bytearray()
        while len(bytes_leidos) < cantidad:
            cantidad_restante = cantidad-len(bytes_leidos)
            bytes_a_leer = min(self.chunk_size, cantidad_restante)
            respuesta = self.socket_cliente.recv(bytes_a_leer)
            if len(respuesta) < bytes_a_leer:
                return bytes_leidos
            bytes_leidos += respuesta
        return bytes_leidos
