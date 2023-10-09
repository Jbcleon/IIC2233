from typing import List
from clases import Tortuga
import pickle


###################
#### ENCRIPTAR ####
###################
def serializar_tortuga(tortuga: Tortuga) -> bytearray:
    try:
        convertida = bytearray(pickle.dumps(tortuga))
    except AttributeError:
        raise ValueError
    else:
        return convertida


def verificar_rango(mensaje: bytearray, inicio: int, fin: int) -> None:
    if inicio < 0 or fin >= len(mensaje) or fin < inicio:
        raise AttributeError
    # levantar AttributeError
    else:
        return None


def codificar_rango(inicio: int, fin: int) -> bytearray:
    barray = bytearray()
    barray.extend(inicio.to_bytes(3, 'big'))
    barray.extend(fin.to_bytes(3, 'big'))
    return barray


def codificar_largo(largo: int) -> bytearray:
    barray = bytearray()
    barray.extend(largo.to_bytes(3, 'big'))
    return barray


def separar_msg(mensaje: bytearray, inicio: int, fin: int) -> List[bytearray]:
    m_extraido = bytearray()
    m_con_mascara = bytearray()
    m_con_mascara.extend(mensaje)
    # Completar
    m_extraido.extend(mensaje[inicio:fin+1])
    if (fin-inicio+1) % 2 != 0:
        m_extraido.reverse()
    aux = 0
    for i in range(inicio, fin+1):
        m_con_mascara[i] = aux
        aux += 1

    return [m_extraido, m_con_mascara]


def encriptar(mensaje: bytearray, inicio: int, fin: int) -> bytearray:
    # Se la damos listas
    verificar_rango(mensaje, inicio, fin)

    m_extraido, m_con_mascara = separar_msg(mensaje, inicio, fin)
    rango_codificado = codificar_rango(inicio, fin)
    return (
        codificar_largo(fin - inicio + 1)
        + m_extraido
        + m_con_mascara
        + rango_codificado
    )


######################
#### DESENCRIPTAR ####
######################
def deserializar_tortuga(mensaje_codificado: bytearray) -> Tortuga:
    try:
        deserializado = pickle.loads(mensaje_codificado)
    except ValueError:
        raise AttributeError
    else:
        return deserializado


def decodificar_largo(mensaje: bytearray) -> int:
    largo = int.from_bytes(mensaje[0:3], byteorder='big')
    return largo


def separar_msg_encriptado(mensaje: bytearray) -> List[bytearray]:
    m_extraido = bytearray()
    m_con_mascara = bytearray()
    rango_codificado = bytearray()
    # Completar
    largo = decodificar_largo(mensaje)
    largo_mensaje = len(mensaje)

    rango_codificado.extend(mensaje[-6:])

    m_extraido.extend(mensaje[3:3+largo])

    if largo % 2 != 0:
        m_extraido.reverse()

    m_con_mascara.extend(mensaje[3+largo:largo_mensaje-6])

    return [m_extraido, m_con_mascara, rango_codificado]


def decodificar_rango(rango_codificado: bytearray) -> List[int]:
    inicio = int.from_bytes(rango_codificado[0:3], byteorder='big')
    fin = int.from_bytes(rango_codificado[3:], byteorder='big')
    # Completar
    return [inicio, fin]


def desencriptar(mensaje: bytearray) -> bytearray:
    separado = separar_msg_encriptado(mensaje)
    rango = decodificar_rango(separado[2])
    largo = decodificar_largo(mensaje)

    inicio = rango[0]
    fin = rango[1]

    m_extraido = separado[0]
    m_con_mascara = separado[1]

    aux = 0
    for i in range(inicio, fin+1):
        m_con_mascara[i] = m_extraido[aux]
        aux += 1

    return m_con_mascara


if __name__ == "__main__":
    # Tortuga
    tama = Tortuga("Tama2")
    print("Nombre: ", tama.nombre)
    print("Edad: ", tama.edad)
    print(tama.celebrar_anivesario())
    print()

    # Encriptar
    original = serializar_tortuga(tama)
    print("Original: ", original)
    encriptado = encriptar(original, 6, 24)
    print("Encriptado: ", encriptado)
    print()

    # Desencriptar
    mensaje = bytearray(b'\x00\x00\x13roT\x07\x8c\x94sesalc\x06\x8c\x00\x00\x00\x00\x00\x80\x04\x958\x00\x00\x00\x01\x02\x03\x04\x05\x06\x07\x08\t\n\x0b\x0c\r\x0e\x0f\x10\x11\x12tuga\x94\x93\x94)\x81\x94}\x94(\x8c\x06nombre\x94\x8c\x05Tama2\x94\x8c\x04edad\x94K\x01ub.\x00\x00\x06\x00\x00\x18')
    desencriptado = desencriptar(mensaje)
    tama = deserializar_tortuga(desencriptado)

    # Tortuga
    print("Tortuga: ", tama)
    print("Nombre: ", tama.nombre)
    print("Edad: ", tama.edad)
