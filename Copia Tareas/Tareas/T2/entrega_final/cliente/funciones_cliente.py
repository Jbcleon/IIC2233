

def validacion_formato(nombre: str) -> bool:
    '''Revisamos que sea alfanumérico'''
    if not nombre.isalnum():
        return False

    '''Revisamos que el largo del nombre cumpla las condiciones'''
    largo_nombre: int = len(nombre)
    if largo_nombre < 3 or largo_nombre > 16:
        return False

    '''Revisamos que contenga almenos una mayúscula'''
    if not any(caracter.isupper() for caracter in nombre):
        return False

    '''Revisamos que contenga almenos un número'''
    if not any(caracter.isdigit() for caracter in nombre):
        return False

    '''Si se cumplen se cumplen todas las condiciones retornamos True'''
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


def juntar_mensaje(mensaje_separado: list[bytearray]) -> bytearray:
    A = mensaje_separado[0]
    B = mensaje_separado[1]
    C = mensaje_separado[2]
    largo_mensaje = len(A)+len(B)+len(C)
    mensaje_junto = bytearray()
    orden = True
    while len(mensaje_junto) < largo_mensaje:
        if orden:
            if len(A) > 0:
                mensaje_junto.append(A.pop(0))
            if len(B) > 0:
                mensaje_junto.append(B.pop(0))
            if len(C) > 0:
                mensaje_junto.append(C.pop(0))
            orden = False

        else:
            if len(C) > 0:
                mensaje_junto.append(C.pop(0))
            if len(B) > 0:
                mensaje_junto.append(B.pop(0))
            if len(A) > 0:
                mensaje_junto.append(A.pop(0))
            orden = True
    return mensaje_junto


def desencriptar_mensaje(mensaje: bytearray) -> str:
    n = int(chr(mensaje.pop(0)))
    largo_mensaje = len(mensaje)
    A = bytearray()
    B = bytearray()
    C = bytearray()

    largo_minimo = largo_mensaje//3
    resto = largo_mensaje % 3
    largo_a = largo_minimo
    largo_b = largo_minimo
    largo_c = largo_minimo
    if resto == 1:
        if largo_minimo % 2 == 0:
            largo_a += 1
        else:
            largo_c += 1
    elif resto == 2:
        largo_b += 1
        if largo_minimo % 2 == 0:
            largo_a += 1
        else:
            largo_c += 1

    if n == 1:
        for _ in range(largo_a):
            A.append(mensaje.pop(0))
        for _ in range(largo_c):
            C.append(mensaje.pop(0))
        for _ in range(largo_b):
            B.append(mensaje.pop(0))

    elif n == 0:
        for _ in range(largo_b):
            B.append(mensaje.pop(0))
        for _ in range(largo_a):
            A.append(mensaje.pop(0))
        for _ in range(largo_c):
            C.append(mensaje.pop(0))

    bytearray_mensaje_desencriptado = juntar_mensaje([A, B, C])

    return bytearray_mensaje_desencriptado


def decodificar_mensaje(lista_mensaje_codificado: list) -> bytearray:
    largo_en_bytes = lista_mensaje_codificado[0]
    largo_mensaje = int.from_bytes(largo_en_bytes, 'big')
    mensaje_decodificado = bytearray()

    for i in range(1, len(lista_mensaje_codificado), 2):
        numero_bloque_bytes = lista_mensaje_codificado[i]
        numero_bloque = int.from_bytes(numero_bloque_bytes, 'big')
        chunk_mensaje = lista_mensaje_codificado[i + 1]
        if numero_bloque == (len(lista_mensaje_codificado) - 1) // 2:
            resto = largo_mensaje % 36
            chunk_mensaje = bytearray()
            for _ in range(resto):
                chunk_mensaje.append(lista_mensaje_codificado[i+1].pop(0))

        mensaje_decodificado.extend(chunk_mensaje)

    return mensaje_decodificado
