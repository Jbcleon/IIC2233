
from PyQt6.QtCore import pyqtSignal, QObject, QThread
from PyQt6.QtWidgets import QMessageBox
from socket import socket, AF_INET, SOCK_STREAM
from funciones_cliente import validacion_formato, encriptar_mensaje, codificar_mensaje
from frontend.ventana_inicio import VentanaInicio
from frontend.ventana_juego import VentanaJuego
from backend.backend import Juego
from pickle import dumps
from mensaje import Mensaje
from thread_escuchar import ThreadEscuchar


class Cliente(QObject):
    senal_iniciar_juego = pyqtSignal(str, int, int, int)

    def __init__(self, port: int, host: str) -> None:
        super().__init__()
        self.usuario: str = None
        self.socket_cliente = socket(AF_INET, SOCK_STREAM)
        self.port = port
        self.host = host
        self.thread_escuchar: QThread = None
        self.mensaje: Mensaje = None
        try:
            self.socket_cliente.connect((self.host, self.port))
            self.conectado = True
            self.escuchar()
        except (ConnectionError):
            print('NO SE PUDO ESTABLECER CONEXIÓN CON EL SERVIDOR :(')
            self.socket_cliente.close()
            self.conectado = False
            exit()
        self.instanciar_ventana_inicio()
        self.instanciar_ventana_juego()

    def escuchar(self) -> None:
        ''' Método encargado crear un QThread que escuche lo que envie el servidor
            y conectar señales para manejar el mensaje'''
        if self.thread_escuchar is None or not self.thread.isRunning():
            self.thread_escuchar = ThreadEscuchar(self.socket_cliente)
            self.thread_escuchar.senal_mensaje_servidor.connect(
                self.recibir_mensaje)
            self.thread_escuchar.senal_mensaje_cierre_servdior.connect(
                self.mostrar_cierre_servidor)
            self.thread_escuchar.start()

    def enviar_mensaje(self, mensaje: Mensaje) -> None:
        ''' Método encargado de encriptar,codificar y enviar un mensaje'''
        mensaje_a_encriptar = bytearray(dumps(mensaje))
        mensaje_encriptado = encriptar_mensaje(mensaje_a_encriptar)
        mensaje_codificado = codificar_mensaje(mensaje_encriptado)
        mensaje_a_enviar = bytearray()
        for elemento in mensaje_codificado:
            mensaje_a_enviar.extend(elemento)
        self.socket_cliente.sendall(mensaje_a_enviar)

    def recibir_mensaje(self, mensaje: Mensaje) -> None:
        ''' Método encargado de manejar un mensaje recibido
            desde el servidor y ejecutar acciones'''
        self.mensaje = mensaje
        if self.mensaje.operacion == 'validar':
            validacion = self.mensaje.informacion[0]
            usuario = self.mensaje.informacion[1]
            if validacion == 'no bloqueado':
                validar_formato = validacion_formato(usuario)
                if validar_formato:
                    self.usuario = usuario
                    nivel = self.mensaje.informacion[2]
                    vidas = self.mensaje.informacion[3]
                    puntaje = self.mensaje.informacion[4]
                    self.crear_juego(usuario, nivel, vidas, puntaje)
                    mensaje = Mensaje(operacion='Conectarse',
                                      informacion=usuario)
                    self.enviar_mensaje(mensaje)
                else:
                    self.ventana_inicial.cambiar_line(
                        'Lea las reglas e ingrese usuario valido')
            else:
                self.ventana_inicial.cambiar_line('Usuario bloqueado')
        elif self.mensaje.operacion == 'actualizar salon fama':
            lista_informacion_salon_fama = self.mensaje.informacion
            self.ventana_inicial.actualizar_salon_fama(
                lista_informacion_salon_fama)
            self.ventana_inicial.empezar()
        elif self.mensaje.operacion == 'Cierre servidor':
            if self.ventana_inicial.isVisible():
                QMessageBox.information(
                    self.ventana_inicial, "Informacion", "Se cerro el servidor.")
                self.ventana_inicial.close()
            if self.ventana_juego.isVisible():
                QMessageBox.information(
                    self.ventana_juego, "Informacion", "Se cerro el servidor.")
                self.ventana_juego.close()

    def obtener_usuarios_salon_fama(self) -> None:
        ''' Método encargado de solicitar datos/ enviar mensaje
            para actualizar salón fama'''
        mensaje = Mensaje(operacion='salon fama')
        self.enviar_mensaje(mensaje)

    def validar_usuario(self, usuario: str) -> None:
        '''Método encargado de solicitar validacion/enviar mensaje sobre usuario'''
        mensaje = Mensaje(operacion='validar', informacion=usuario)
        self.enviar_mensaje(mensaje)

    def pasar_nivel(self, usuario: str, nivel: int, vidas: int,
                    puntaje_nivel: float, puntaje_acumulado: float) -> None:
        '''Método encargado de enviar datos cuando el usuario pase un nivel'''
        mensaje = Mensaje(operacion='pasar nivel', informacion=[
                          usuario, nivel, vidas, puntaje_nivel, puntaje_acumulado])
        self.enviar_mensaje(mensaje)

    def avisar_derrota(self, usuario: str) -> None:
        '''Método encargado de avisar al servidor del término de partida por derrota'''
        mensaje = Mensaje(operacion='derrota', informacion=usuario)
        self.enviar_mensaje(mensaje)

    def instanciar_ventana_inicio(self) -> None:
        ''' Método encargado de crear ventana inicio, conectar senales y solicitar
            datos para actualizar salón fama'''
        self.ventana_inicial = VentanaInicio()
        self.ventana_inicial.senal_validacion_usuario.connect(
            self.validar_usuario)
        self.obtener_usuarios_salon_fama()

    def instanciar_ventana_juego(self) -> None:
        '''Método encargado de crear ventana juego'''
        self.ventana_juego = VentanaJuego()

    def mostrar_cierre_servidor(self) -> None:
        '''Método encargado de avisar que se cerró el servidor y cerrar ventanas'''
        if self.ventana_inicial.isVisible():
            QMessageBox.information(
                self.ventana_inicial, "Informacion", "Se cerro el servidor.")
            self.ventana_inicial.close()
        if self.ventana_juego.isVisible():
            QMessageBox.information(
                self.ventana_juego, "Informacion", "Se cerro el servidor.")
            self.ventana_juego.close()

    def crear_juego(self, usuario: str, nivel: int, vidas: int, puntaje: int) -> None:
        '''Método encargado de crear juego y conectar senales'''
        self.juego = Juego(usuario, nivel, vidas, puntaje)
        self.juego.senal_cerrar_ventana.connect(
            self.ventana_inicial.hide)
        self.juego.senal_abrir_juego.connect(self.iniciar_juego)
        self.juego.senal_aparecer_elemento_grilla.connect(
            self.ventana_juego.laberinto.definir_elemento_grilla)
        self.juego.senal_aparecer_personaje.connect(
            self.ventana_juego.laberinto.aparecer_personajes)
        self.ventana_juego.senal_mover_conejo.connect(
            self.juego.mover_conejo)
        self.juego.senal_mover.connect(
            self.ventana_juego.laberinto.mover_elemento)
        self.juego.senal_ocultar_label.connect(
            self.ventana_juego.laberinto.ocultar_labels)
        self.juego.senal_mostrar_zanahoria.connect(
            self.ventana_juego.laberinto.mostrar_elemento)
        self.juego.senal_ocultar_zanahoria.connect(
            self.ventana_juego.laberinto.ocultar_elemento)
        self.juego.senal_actualizar_tiempo.connect(
            self.ventana_juego.actualizar_label_tiempo)
        self.juego.senal_actualizar_vidas.connect(
            self.ventana_juego.actualizar_label_vidas)
        self.ventana_juego.menu.senal_pausar_juego.connect(
            self.juego.pausar_juego)
        self.juego.senal_definir_sprite_principal.connect(
            self.ventana_juego.laberinto.definir_sprite_principal)
        self.juego.senal_reproducir_audio_victoria.connect(
            self.ventana_juego.empezar_sonido_victoria)
        self.juego.senal_reproducir_audio_derrota.connect(
            self.ventana_juego.empezar_sonido_derrota)
        self.juego.senal_eliminar_elementos.connect(
            self.ventana_juego.laberinto.eliminar_elementos_grilla)
        self.juego.senal_eliminar_elementos.connect(
            self.ventana_juego.laberinto.eliminar_personajes)
        self.juego.senal_mostrar_final.connect(
            self.ventana_juego.mostrar_final)
        self.juego.senal_pasar_nivel.connect(self.pasar_nivel)
        self.juego.senal_avisar_derrota.connect(self.avisar_derrota)
        self.ventana_juego.senal_cheatcode_eliminar_villanos.connect(
            self.juego.activar_cheatcode_enemigos)
        self.ventana_juego.senal_cheatcode_tiempo_vidas.connect(
            self.juego.activar_cheatcode_vidas_tiempo)
        self.juego.senal_eliminar_elementos_cheatcode.connect(
            self.ventana_juego.laberinto.eliminar_elementos_con_movimiento)
        self.ventana_juego.senal_recoger_item.connect(self.juego.recoger_item)
        self.juego.senal_guardar_item.connect(
            self.ventana_juego.menu.aparecer_item_inventario)
        self.juego.senal_eliminar_elemento.connect(
            self.ventana_juego.laberinto.eliminar_elemento)
        self.ventana_juego.menu.senal_usar_item.connect(self.juego.usar_item)
        self.ventana_juego.laberinto.senal_avisar_click.connect(
            self.juego.posicionar_bomba)
        self.juego.senal_permitir_uso_item.connect(
            self.ventana_juego.laberinto.cambio_bool_uso_item_celdas)
        self.juego.senal_permitir_uso_item.connect(
            self.ventana_juego.cambio_bool_uso_item_celdas)
        self.ventana_juego.laberinto.senal_click_invalido.connect(
            self.ventana_juego.mostrar_label_invalida)
        self.juego.senal_casilla_invalida.connect(
            self.ventana_juego.mostrar_label_invalida)
        self.juego.senal_aparecer_explosion.connect(
            self.ventana_juego.laberinto.aparecer_sprite_bomba)
        self.juego.senal_eliminar_bombas.connect(self.ventana_juego.laberinto.ocultar_sprite_bombas)
        self.juego.senal_cambiar_tiempo_lobo.connect(self.ventana_juego.laberinto.cambiar_tiempo_lobo)
        self.juego.iniciar_juego()

    def iniciar_juego(self) -> None:
        '''Método encargado de llamar el show de ventana juego'''
        self.ventana_juego.show()
