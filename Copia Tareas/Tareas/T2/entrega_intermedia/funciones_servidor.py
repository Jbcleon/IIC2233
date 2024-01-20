def usuario_permitido(nombre: str, usuarios_no_permitidos: list[str]) -> bool:
    """Revisamos si esta en la lista de usuarios no permitidos"""
    if nombre in usuarios_no_permitidos:
        return False

    '''Si no está en la lista de no permitidos retornamos True'''
    return True


def serializar_mensaje(mensaje: str) -> bytearray:
    return bytearray(mensaje.encode('UTF-8'))


def separar_mensaje(mensaje: bytearray) -> list[bytearray]:
    '''Definimos las 3 separaciones'''
    A: bytearray = bytearray()
    B: bytearray = bytearray()
    C: bytearray = bytearray()

    '''Definimos largo mensaje'''
    largo_mensaje: int = len(mensaje)
    orden: list = [A, B, C]
    '''Contamos el numero de veces en el que se utilizó el método reverse'''
    reverse: int = 0
    while len(A)+len(B)+len(C) < largo_mensaje:

        ''' Quitamos un elemento al bytearray mensaje con el método pop y eso nos retorna un int
            por lo que luego podemos utilizar el método append
        '''
        if len(mensaje) > 0:
            orden[0].append(mensaje.pop(0))
        if len(mensaje) > 0:
            orden[1].append(mensaje.pop(0))
        if len(mensaje) > 0:
            orden[2].append(mensaje.pop(0))
        orden.reverse()
        reverse += 1

    if reverse % 2 == 0:
        return orden
    else:
        orden.reverse()
        return orden


def encriptar_mensaje(mensaje: bytearray) -> bytearray:
    mensaje_separado = separar_mensaje(mensaje)
    A: bytearray = mensaje_separado[0]
    B: bytearray = mensaje_separado[1]
    C: bytearray = mensaje_separado[2]

    suma: int = A[0]+B[len(B)-1]+C[0]

    '''Definimos el mensaje_encriptado'''
    mensaje_encriptado: bytearray = bytearray()
    if suma % 2 == 0:

        '''Agregamos los valores con n=1 para indicar que la suma de elementos es par'''
        mensaje_encriptado.extend(b'1')
        mensaje_encriptado.extend(A)
        mensaje_encriptado.extend(C)
        mensaje_encriptado.extend(B)

        return mensaje_encriptado
    else:
        '''Agregamos n=0 para indicar que la suma de elementos es impar'''
        mensaje_encriptado.extend(b'0')
        mensaje_encriptado.extend(B)
        mensaje_encriptado.extend(A)
        mensaje_encriptado.extend(C)

        return mensaje_encriptado


def codificar_mensaje(mensaje: bytearray) -> list[bytearray]:
    lista_mensaje_codificado: list = []
    '''Calculamos largo del mensaje'''
    largo_mensaje: int = len(mensaje)

    '''Transformamos el int en 4 bytes'''
    largo_bytes: bytearray = bytearray((largo_mensaje).to_bytes(4, 'big'))

    '''Agregamos el bytearray del largo del mensaje'''
    lista_mensaje_codificado.append(largo_bytes)

    '''Definimos el tamaño del chunk'''
    TAMANO_CHUNK = 36

    '''Dividimos el mensaje en bloques de 36 bytes'''
    # Inicializamos una variable encargada del número de bloque
    numero_bloque = 0
    for i in range(0, len(mensaje), TAMANO_CHUNK):
        numero_bloque += 1

        '''Agregamos como bytearray el número de bloque a la lista a retornar'''
        lista_mensaje_codificado.append(
            bytearray(numero_bloque.to_bytes(4, 'big')))

        chunk = bytearray(mensaje[i:i+TAMANO_CHUNK])
        '''Comprobamos si el tamaño de el chunk es menor que 36 para agregar bytes 0'''
        if len(chunk) < 36:
            while len(chunk) < 36:
                chunk.append(0)

        '''Agregamos el bytearray chunk'''
        lista_mensaje_codificado.append(chunk)

    return lista_mensaje_codificado
