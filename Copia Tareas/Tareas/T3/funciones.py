from utilidades import Funciones
import datetime


def comparacion_titulo_mas_largo(elemento1, elemento2):
    ''' Función encargada de comparar dos películas, es caso de que
        sus titulos tengan el mismo largo se pasa a la seiguiente 
        verificación, en caso de que tengan el mismo rating se pasa
        a la siguiente verificación.'''

    posicion1 = elemento1[0]
    pelicula1 = elemento1[1]
    posicion2 = elemento2[0]
    pelicula2 = elemento2[1]

    if len(pelicula1.titulo) > len(pelicula2.titulo):
        return elemento1
    elif len(pelicula1.titulo) < len(pelicula2.titulo):
        return elemento2

    if pelicula1.rating > pelicula2.rating:
        return elemento1
    elif pelicula1.rating < pelicula2.rating:
        return elemento2

    if posicion1 > posicion2:
        return elemento1
    elif posicion2 > posicion1:
        return elemento2


def cambiar_fecha(funcion: Funciones):
    ''' Función encargada de cambiar la fecha de una Función y retornar una nueva
        con la fecha normalizada'''
    dia = funcion.fecha[0:2]
    mes = funcion.fecha[3:5]
    año = funcion.fecha[-2:]

    if int(año) < 24:
        año = f'20{año}'
    else:
        año = f'19{año}'
    fecha_normalizada = f'{año}-{mes}-{dia}'
    return Funciones(funcion.id, funcion.numero_sala, funcion.id_pelicula, funcion.horario,
                     fecha_normalizada)


def comparacion_mayor_rating(elemento1, elemento2):
    '''
        Función encargada de comparar elementos, en primera instancia según rating,
        si son iguales según posición
    '''
    posicion1 = elemento1[0]
    pelicula1 = elemento1[1]
    posicion2 = elemento2[0]
    pelicula2 = elemento2[1]

    if pelicula1.rating > pelicula2.rating:
        return elemento1
    elif pelicula1.rating < pelicula2.rating:
        return elemento2

    if posicion1 < posicion2:
        return elemento1
    elif posicion2 < posicion1:
        return elemento2


def buscar_genero(id_pelicula, lista_peliculas) -> str:
    '''
    Función encargada de retornar el género de una pelicula
    según su id.
    '''
    genero = [
        elemento.genero for elemento in lista_peliculas if elemento.id == id_pelicula]
    return genero[0]


def comparar_repeticion(elemento1, elemento2):
    '''
        Función encargada de comparar elementos en primera instancia
        según las repeticiones, si son iguales se retorna el primer elemento
    '''
    repeticiones1 = elemento1[1]
    repeticiones2 = elemento2[1]

    if repeticiones1 > repeticiones2:
        return elemento1
    elif repeticiones2 > repeticiones1:
        return elemento2

    return elemento1


def comparacion_rating(pelicula1, pelicula2):
    '''
        Función encargada de comparar elementos en primera instancia
        según el rating, si son iguales se retorna el primer elemento
    '''
    if pelicula1.rating > pelicula2.rating:
        return pelicula1
    elif pelicula1.rating < pelicula2.rating:
        return pelicula2

    return pelicula1


def convertir_a_datetime(fecha):
    '''
    Función que utiliza el modulo datetime para cambiar el formato de fecha
    '''
    dia = fecha[0:2]
    mes = fecha[3:5]
    año = fecha[-2:]
    if len(fecha) == 8:
        if int(año) < 24:
            año = f'20{año}'
        else:
            año = f'19{año}'
        fecha = f'{dia}-{mes}-{año}'

    return datetime.datetime.strptime(fecha, "%d-%m-%Y")


def fecha_entre_fechas(fecha, fecha_inicio, fecha_termino) -> bool:
    '''
    Función encargada de comparar fechas en formato date time,
    para corroborar si una fecha esta entre un rango dado.
    '''
    fecha = convertir_a_datetime(fecha)
    fecha_inicio = convertir_a_datetime(fecha_inicio)
    fecha_termino = convertir_a_datetime(fecha_termino)

    return fecha_inicio <= fecha <= fecha_termino
