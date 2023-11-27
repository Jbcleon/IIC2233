import socket
from threading import Thread, Lock
from pickle import loads, dumps
from os.path import join
from funciones_servidor import (encriptar_mensaje,
                                desencriptar_mensaje, codificar_mensaje,
                                decodificar_mensaje)

from mensaje import Mensaje


class Servidor:
    lock_modificar_archivo = Lock()

    def __init__(self, port: int, host: str) -> None:
        self.port = port
        self.host = host
        self.chunk_size = 2**16
        self.sockets = {}
        self.usuarios_bloqueados = ['Julian1', 'Francisca1', 'VicenteAlfaro1']
        self.socket_servidor = socket.socket(
            socket.AF_INET, socket.SOCK_STREAM)
        self.bind_listen()
        self.aceptar_conexiones()
        self.crear_diccionario_jugadores()

    def bind_listen(self) -> None:
        ''' Método encargado de enlazar el servidor al host y puerto correspondiente
            y activar el método listen'''
        self.socket_servidor.bind((self.host, self.port))
        self.socket_servidor.listen()

    def aceptar_conexiones(self) -> None:
        '''Método encargado de crear un Thread que acepte conexiones'''
        thread_conecciones = Thread(target=self.aceptar_conexiones_thread)
        thread_conecciones.start()

    def aceptar_conexiones_thread(self) -> None:
        ''' Método target del thread que acepta conexiones y crea thread que
            escuchan a cada cliente'''
        while True:
            try:
                socket_cliente, address = self.socket_servidor.accept()

                self.sockets[socket_cliente] = address
                print(
                    '-----------------------------------------------------------------------')
                print(f"[{self.sockets[socket_cliente]}] CLIENTE CONECTADO")
                print(
                    '-----------------------------------------------------------------------')
                escuchando_cliente_thread = Thread(
                    target=self.escuchar_cliente_thread,
                    args=(socket_cliente, self.lock_modificar_archivo), daemon=True)
                escuchando_cliente_thread.start()
            except ConnectionError:
                mensaje = Mensaje(operacion='Cierre servidor')
                for socket_cliente in self.sockets.keys():
                    self.enviar_mensaje(mensaje, socket_cliente)
                self.socket_servidor.close()

    def escuchar_cliente_thread(self, socket_cliente: socket.socket, lock: Lock) -> None:
        '''Método target de cada thread que escucha a un cliente'''
        while True:
            mensaje_codificado = []
            largo_mensaje_bytes = self.recibir_bytes(socket_cliente, 4)
            mensaje_codificado.append(largo_mensaje_bytes)
            largo_mensaje_int = int.from_bytes(largo_mensaje_bytes, 'big')
            cantidad_elementos = (((largo_mensaje_int // 36)+1))*2
            while len(mensaje_codificado) < cantidad_elementos+1:
                numero_bloque = self.recibir_bytes(socket_cliente, 4)
                bloque = self.recibir_bytes(socket_cliente, 36)
                mensaje_codificado.append(numero_bloque)
                mensaje_codificado.append(bloque)

            if largo_mensaje_int == 0:
                print(
                    '-----------------------------------------------------------------------')
                print(f"[{self.sockets[socket_cliente]}] CLIENTE DESCONECTADO")
                del self.sockets[socket_cliente]
                print(
                    '-----------------------------------------------------------------------')
                break
            try:
                self.manejar_mensaje(mensaje_codificado, socket_cliente, lock)
            except ConnectionError:
                print(
                    '-----------------------------------------------------------------------')
                print(f"[{self.sockets[socket_cliente]}] CLIENTE DESCONECTADO")
                del self.sockets[socket_cliente]
                print(
                    '-----------------------------------------------------------------------')
                break

    def recibir_bytes(self, socket_cliente: socket.socket, cantidad: int) -> bytearray:
        '''Método encargado de recibir bytes correctamente'''
        bytes_leidos = bytearray()
        while len(bytes_leidos) < cantidad:
            cantidad_restante = cantidad-len(bytes_leidos)
            bytes_a_leer = min(self.chunk_size, cantidad_restante)
            respuesta = socket_cliente.recv(bytes_a_leer)
            if len(respuesta) < bytes_a_leer:
                return bytes_leidos
            bytes_leidos += respuesta
        return bytes_leidos

    def manejar_mensaje(self, mensaje_codificado: list,
                        socket_cliente: socket.socket, lock: Lock) -> None:
        '''Método encagado de manejar el mensaje recibido de cada cliente y ejecutar acciones'''
        self.crear_diccionario_jugadores()
        mensaje_decodificado = decodificar_mensaje(mensaje_codificado)
        mensaje_desencriptado = desencriptar_mensaje(mensaje_decodificado)
        mensaje_final: Mensaje = loads(mensaje_desencriptado)
        if mensaje_final.operacion == 'salon fama':
            lista_informacion_salon_fama = self.crear_lista_salon_fama()
            respuesta = Mensaje(operacion='actualizar salon fama',
                                informacion=lista_informacion_salon_fama, estado='ok')
            self.enviar_mensaje(respuesta, socket_cliente)
        elif mensaje_final.operacion == 'validar':
            usuario = mensaje_final.informacion
            if usuario in self.usuarios_bloqueados:
                validacion = 'bloqueado'
                respuesta = Mensaje(operacion='validar', informacion=[validacion,
                                                                      usuario])
            else:
                validacion = 'no bloqueado'
                if usuario in self.jugadores_existentes.keys():
                    info_usuario = self.jugadores_existentes[usuario]
                    nivel = int(info_usuario[0])
                    vidas = int(info_usuario[1])
                    puntaje = int(info_usuario[2])
                    if nivel == 3:
                        nivel = 1
                        vidas = 3
                        puntaje = 0
                    else:
                        nivel += 1
                        vidas = max(1, vidas-nivel+1)
                else:
                    nivel = 1
                    vidas = 3
                    puntaje = 0
                respuesta = Mensaje(operacion='validar', informacion=[validacion,
                                                                      usuario, nivel,
                                                                      vidas, puntaje])
            self.enviar_mensaje(respuesta, socket_cliente)
        elif mensaje_final.operacion == 'Conectarse':
            usuario = mensaje_final.informacion
            print(
                '-----------------------------------------------------------------------')
            print(
                f'Jugador: {usuario} | Evento: {mensaje_final.operacion} | Detalles: -')
            print(
                '-----------------------------------------------------------------------')
        elif mensaje_final.operacion == 'pasar nivel':
            informacion = mensaje_final.informacion
            usuario = informacion[0]
            nivel = informacion[1]
            vidas = informacion[2]
            puntaje_nivel = informacion[3]
            puntaje_acumulado = informacion[4]
            if nivel == 3:
                print(
                    '-----------------------------------------------------------------------')
                print(
                    f'''Jugador: {usuario} | Evento: Termino de partida | Detalles: 
                    Puntaje acumulado: {puntaje_acumulado} ''')
                print(
                    '-----------------------------------------------------------------------')
            else:
                print(
                    '-----------------------------------------------------------------------')
                print(
                    f'''Jugador: {usuario} | Evento: Pasar nivel |
                    Detalles: Puntaje nivel: {puntaje_nivel}''')
                print(
                    '-----------------------------------------------------------------------')
            self.actualizar_archivo_puntajes(
                usuario, nivel, vidas, puntaje_acumulado, lock)
        elif mensaje_final.operacion == 'derrota':
            usuario = mensaje_final.informacion
            print(
                '-----------------------------------------------------------------------')
            print(
                f'Jugador: {usuario} | Evento: Termino de partida | Detalles: Derrota ')
            print(
                '-----------------------------------------------------------------------')

    def enviar_mensaje(self, mensaje: Mensaje, socket_cliente: socket.socket) -> None:
        '''Método encargado de enviar mensaje a cliente'''
        mensaje_a_encriptar = bytearray(dumps(mensaje))
        mensaje_encriptado = encriptar_mensaje(mensaje_a_encriptar)
        mensaje_codificado = codificar_mensaje(mensaje_encriptado)
        mensaje_a_enviar = bytearray()
        for elemento in mensaje_codificado:
            mensaje_a_enviar.extend(elemento)
        socket_cliente.sendall(mensaje_a_enviar)

    def crear_diccionario_jugadores(self) -> None:
        '''Método encargado de crear un diccionario con usuarios y su información'''
        self.jugadores_existentes = {}
        with open(join('puntaje.txt'), 'r') as archivo:
            lineas_en_archivo = archivo.readlines()
            for linea in lineas_en_archivo:
                informacion = linea.strip().split(',')
                usuario = informacion[0]
                datos_usuario = [int(informacion[1].strip()), int(informacion[2].strip()), float(
                    informacion[3].strip())]
                self.jugadores_existentes[usuario] = datos_usuario

    def crear_lista_salon_fama(self) -> None:
        '''Método encargado de crear una lista con jugadores top 5'''
        jugadores_existentes_ordenados = sorted(
            self.jugadores_existentes.items(), key=lambda x: x[1][2], reverse=True)
        jugadores_salon_fama = jugadores_existentes_ordenados[:5]
        lista_strings_salon_fama = []
        for i, (usuario, datos_usuario) in enumerate(jugadores_salon_fama):
            lista_strings_salon_fama.append(
                f'{i+1}. {usuario}: {datos_usuario[2]} puntos')
        return lista_strings_salon_fama

    def actualizar_archivo_puntajes(self, usuario: str, nivel: int, vidas: int,
                                    puntaje: float, lock: Lock):
        '''Método encargado de actualizar el archivo de puntajes según los datos dados'''
        with lock:
            with open(join('puntaje.txt'), 'r') as archivo:
                lineas_en_archivo = archivo.readlines()
            usuario_existente = False
            for i, linea in enumerate(lineas_en_archivo):
                informacion_usuario = linea.strip().split(',')
                usuario_en_archivo = informacion_usuario[0]

                if usuario_en_archivo == usuario:
                    lineas_en_archivo[i] = f'{usuario},{nivel},{vidas},{puntaje}\n'
                    usuario_existente = True
            with open(join('puntaje.txt'), 'w') as archivo:
                if usuario_existente:
                    archivo.writelines(lineas_en_archivo)
                else:
                    lineas_en_archivo.append(
                        f'{usuario}, {nivel}, {vidas}, {puntaje}\n')
                    archivo.writelines(lineas_en_archivo)
            self.crear_diccionario_jugadores()
