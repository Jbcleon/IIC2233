
import collections
import functools
import math
import utilidades

from typing import Generator
from funciones import (comparacion_titulo_mas_largo, cambiar_fecha,
                       comparacion_mayor_rating, buscar_genero,
                       comparar_repeticion, comparacion_rating, fecha_entre_fechas)


def peliculas_genero(generador_peliculas: Generator, genero: str) -> Generator:
    return filter(lambda elemento: elemento.genero == genero, generador_peliculas)


def personas_mayores(generador_personas: Generator, edad: int) -> Generator:
    return filter(lambda elemento: elemento.edad >= edad, generador_personas)


def funciones_fecha(generador_funciones: Generator, fecha: str) -> Generator:
    dia = fecha[0:2]
    mes = fecha[3:5]
    año = fecha[-2:]
    fecha = f'{dia}-{mes}-{año}'
    return filter(lambda elemento: elemento.fecha == fecha, generador_funciones)


def titulo_mas_largo(generador_peliculas: Generator) -> str:
    lista_peliculas = enumerate([elemento for elemento in generador_peliculas])
    elemento = functools.reduce(comparacion_titulo_mas_largo, lista_peliculas)
    return elemento[1].titulo


def normalizar_fechas(generador_funciones: Generator) -> Generator:
    return map(lambda elemento: cambiar_fecha(elemento), generador_funciones)


def personas_reservas(generador_reservas: Generator):
    return {elemento.id_persona for elemento in generador_reservas}


def peliculas_en_base_al_rating(generador_peliculas: Generator, genero: str,
                                rating_min: int, rating_max: int) -> Generator:
    return filter(lambda elemento: elemento.genero == genero and elemento.rating >= rating_min and
                  elemento.rating <= rating_max, generador_peliculas)


def mejores_peliculas(generador_peliculas: Generator):
    lista_peliculas = [pelicula for pelicula in generador_peliculas]
    if len(lista_peliculas) < 20:
        return (pelicula for pelicula in lista_peliculas)
    else:
        lista_peliculas.sort(key=lambda elemento: elemento.id)
        lista_peliculas.sort(key=lambda elemento: -elemento.rating)
        lista_peliculas = lista_peliculas[:20]
        return (pelicula for pelicula in lista_peliculas)


def pelicula_genero_mayor_rating(generador_peliculas: Generator, genero: str) -> str:
    generador_peliculas_filtradas = filter(
        lambda elemento: elemento.genero == genero, generador_peliculas)
    lista_peliculas = [pelicula for pelicula in generador_peliculas_filtradas]
    if not len(lista_peliculas):
        return ""
    else:
        lista_peliculas = enumerate(lista_peliculas)
        elemento = functools.reduce(comparacion_mayor_rating, lista_peliculas)
        return elemento[1].titulo


def fechas_funciones_pelicula(generador_peliculas: Generator, generador_funciones: Generator,
                              titulo: str):
    generador_pelicula = filter(lambda elemento: elemento.titulo == titulo,
                                generador_peliculas)
    lista_pelicula = [elemento for elemento in generador_pelicula]
    if not len(lista_pelicula):
        return (elemento for elemento in lista_pelicula)
    else:
        id_pelicula_filtrada = lista_pelicula[0].id
        funciones_pelicula = filter(lambda elemento: elemento.id_pelicula == id_pelicula_filtrada,
                                    generador_funciones)
        lista_funciones_peliculas = [
            elemento for elemento in funciones_pelicula]
        if not len(lista_funciones_peliculas):
            return (elemento for elemento in lista_funciones_peliculas)
        else:
            return (elemento.fecha for elemento in lista_funciones_peliculas)


def genero_mas_transmitido(generador_peliculas: Generator, generador_funciones: Generator,
                           fecha: str) -> str:
    dia = fecha[0:2]
    mes = fecha[3:5]
    año = fecha[-2:]
    fecha = f'{dia}-{mes}-{año}'
    funciones_por_fecha = filter(
        lambda elemento: elemento.fecha == fecha, generador_funciones)
    lista_funciones_fecha = [elemento for elemento in funciones_por_fecha]
    if not len(lista_funciones_fecha):
        return ""
    else:
        id_peliculas = map(lambda elemento: elemento.id_pelicula,
                           lista_funciones_fecha)
        lista_id_peliculas = [elemento for elemento in id_peliculas]
        lista_peliculas = [elemento for elemento in generador_peliculas]
        generos = map(lambda elemento: buscar_genero(
            elemento, lista_peliculas), lista_id_peliculas)
        lista_generos = [elemento for elemento in generos]
        diccionario_generos = collections.Counter(lista_generos)
        genero_mas_transmitido = functools.reduce(
            comparar_repeticion, diccionario_generos.items())
        return genero_mas_transmitido[0]


def id_funciones_genero(generador_peliculas: Generator, generador_funciones: Generator,
                        genero: str):
    peliculas_genero = filter(
        lambda elemento: elemento.genero == genero, generador_peliculas)
    lista_id_peliculas = [elemento.id for elemento in peliculas_genero]
    funciones_id_pelicula = filter(
        lambda elemento: elemento.id_pelicula in lista_id_peliculas, generador_funciones)
    return (elemento.id for elemento in funciones_id_pelicula)


def butacas_por_funcion(generador_reservas: Generator, generador_funciones: Generator,
                        id_funcion: int) -> int:
    funciones_id = filter(lambda elemento: elemento.id ==
                          id_funcion, generador_funciones)
    lista_id = [elemento.id for elemento in funciones_id]
    reservas_funcion = filter(lambda elemento: elemento.id_funcion in lista_id,
                              generador_reservas)
    lista_butacas = [elemento.numero_butaca for elemento in reservas_funcion]
    return len(lista_butacas)


def salas_de_pelicula(generador_peliculas: Generator, generador_funciones: Generator,
                      nombre_pelicula: str):
    pelicula = filter(lambda elemento: elemento.titulo ==
                      nombre_pelicula, generador_peliculas)
    id_pelicula = [elemento.id for elemento in pelicula]
    funciones_id_pelicula = filter(lambda elemento: elemento.id_pelicula in id_pelicula,
                                   generador_funciones)
    return (elemento.numero_sala for elemento in funciones_id_pelicula)


def nombres_butacas_altas(generador_personas: Generator, generador_peliculas: Generator,
                          generador_reservas: Generator, generador_funciones: Generator,
                          titulo: str, horario: int):
    peliculas_titulo = filter(lambda elemento: elemento.titulo == titulo,
                              generador_peliculas)
    lista_id_peliculas = [elemento.id for elemento in peliculas_titulo]
    funciones_id_pelicula = filter(lambda elemento: elemento.id_pelicula in lista_id_peliculas and
                                   elemento.horario == horario, generador_funciones)
    lista_id_funciones = [elemento.id for elemento in funciones_id_pelicula]
    reservas_id_funciones = filter(lambda elemento: elemento.id_funcion in lista_id_funciones,
                                   generador_reservas)
    id_personas = map(lambda elemento: elemento.id_persona,
                      reservas_id_funciones)
    lista_id_personas = [elemento for elemento in id_personas]
    personas = filter(lambda elemento: elemento.id in lista_id_personas,
                      generador_personas)
    return {elemento.nombre for elemento in personas}


def nombres_persona_genero_mayores(generador_personas: Generator, generador_peliculas: Generator,
                                   generador_reservas: Generator, generador_funciones: Generator,
                                   nombre_pelicula: str, genero: str, edad: int):
    peliculas_titulo = filter(lambda elemento: elemento.titulo == nombre_pelicula,
                              generador_peliculas)
    lista_id_peliculas = [elemento.id for elemento in peliculas_titulo]
    funciones_id_pelicula = filter(lambda elemento: elemento.id_pelicula in lista_id_peliculas,
                                   generador_funciones)
    lista_id_funciones = [elemento.id for elemento in funciones_id_pelicula]
    reservas_id_funciones = filter(
        lambda elemento: elemento.id_funcion in lista_id_funciones, generador_reservas)
    id_personas = map(lambda elemento: elemento.id_persona,
                      reservas_id_funciones)
    lista_id_personas = [elemento for elemento in id_personas]
    personas = filter(lambda elemento: elemento.id in lista_id_personas and
                      elemento.edad >= edad and elemento.genero == genero, generador_personas)
    return {elemento.nombre for elemento in personas}


def genero_comun(generador_personas: Generator, generador_peliculas: Generator,
                 generador_reservas: Generator, generador_funciones: Generator,
                 id_funcion: int) -> str:
    funciones_id = filter(lambda elemento: elemento.id ==
                          id_funcion, generador_funciones)
    lista_funciones_id = [elemento for elemento in funciones_id]
    lista_id_funcion = [elemento.id for elemento in lista_funciones_id]
    lista_id_pelicula = [
        elemento.id_pelicula for elemento in lista_funciones_id]
    pelicula = filter(
        lambda elemento: elemento.id in lista_id_pelicula, generador_peliculas)
    nombre_pelicula = [elemento.titulo for elemento in pelicula][0]
    reservas_id_funcion = filter(
        lambda elemento: elemento.id_funcion in lista_id_funcion, generador_reservas)
    id_personas = map(lambda elemento: elemento.id_persona,
                      reservas_id_funcion)
    lista_id_personas = [elemento for elemento in id_personas]
    personas = filter(
        lambda elemento: elemento.id in lista_id_personas, generador_personas)
    generos = map(lambda elemento: elemento.genero, personas)
    lista_generos = [elemento for elemento in generos]
    diccionario_generos = collections.Counter(lista_generos)
    genero_mas_repetido = functools.reduce(
        comparar_repeticion, diccionario_generos.items())[0]
    cantidad_max_repeticiones = diccionario_generos[genero_mas_repetido]
    generos_repetidos = filter(
        lambda elemento: elemento[1] == cantidad_max_repeticiones, diccionario_generos.items())
    lista_generos_repetidos = [elemento for elemento in generos_repetidos]
    parte_comun = f"En la función {id_funcion} de la película {nombre_pelicula}"
    if len(lista_generos_repetidos) == 1:
        genero1 = lista_generos_repetidos[0][0]
        return f'''{parte_comun} la mayor parte del público es {genero1}.'''
    elif len(lista_generos_repetidos) == 2:
        genero1 = lista_generos_repetidos[0][0]
        genero2 = lista_generos_repetidos[1][0]
        extra2 = f'''se obtiene que la mayor parte del público es de {genero1} y {genero2}'''
        return f'''{parte_comun} {extra2} con la misma cantidad de personas.'''
    elif len(diccionario_generos) == len(lista_generos_repetidos):
        extra3 = f'''se obtiene que la cantidad de personas es igual para todos los géneros.'''
        return f'''{parte_comun} {extra3}'''


def edad_promedio(generador_personas: Generator, generador_peliculas: Generator,
                  generador_reservas: Generator, generador_funciones: Generator,
                  id_funcion: int) -> str:
    funciones_id = filter(lambda elemento: elemento.id ==
                          id_funcion, generador_funciones)
    lista_funciones_id = [elemento for elemento in funciones_id]
    lista_id_funcion = [elemento.id for elemento in lista_funciones_id]
    lista_id_pelicula = [
        elemento.id_pelicula for elemento in lista_funciones_id]
    pelicula = filter(
        lambda elemento: elemento.id in lista_id_pelicula, generador_peliculas)
    nombre_pelicula = [elemento.titulo for elemento in pelicula][0]
    reservas_id_funcion = filter(
        lambda elemento: elemento.id_funcion in lista_id_funcion, generador_reservas)
    id_personas = map(lambda elemento: elemento.id_persona,
                      reservas_id_funcion)
    lista_id_personas = [elemento for elemento in id_personas]
    personas = filter(
        lambda elemento: elemento.id in lista_id_personas, generador_personas)
    edades = map(lambda elemento: elemento.edad, personas)
    lista_edades = [elemento for elemento in edades]
    edad_promedio = sum(lista_edades)/len(lista_edades)
    edad_promedio = math.ceil(edad_promedio)
    parte_comun = f"En la función {id_funcion} de la película {nombre_pelicula}"
    return f'''{parte_comun} la edad promedio del público es {edad_promedio}.'''


def obtener_horarios_disponibles(generador_peliculas: Generator, generador_reservas: Generator,
                                 generador_funciones: Generator, fecha_funcion: str,
                                 reservas_maximas: int):
    funciones_por_fecha = filter(
        lambda elemento: elemento.fecha == fecha_funcion, generador_funciones)
    lista_funciones = [elemento for elemento in funciones_por_fecha]
    id_peliculas = [elemento.id_pelicula for elemento in lista_funciones]
    peliculas = filter(
        lambda elemento: elemento.id in id_peliculas, generador_peliculas)
    lista_peliculas = [elemento for elemento in peliculas]
    pelicula_mayor_rating = functools.reduce(
        comparacion_rating, lista_peliculas)
    id_pelicula_mayor_rating = pelicula_mayor_rating.id
    lista_funciones_pelicula = [elemento for elemento in lista_funciones
                                if elemento.id_pelicula == id_pelicula_mayor_rating]
    lista_id_funciones_peliculas = [
        elemento.id for elemento in lista_funciones_pelicula]
    reservas_funcion = filter(
        lambda elemento: elemento.id_funcion in lista_id_funciones_peliculas, generador_reservas)
    lista_id_funcion_reserva = [
        elemento.id_funcion for elemento in reservas_funcion]
    cantidad_reservas = collections.Counter(lista_id_funcion_reserva)
    funciones_no_disponibles = filter(
        lambda elemento: elemento[1] >= reservas_maximas, cantidad_reservas.items())
    lista_funciones_no_disponibles = [elemento[0]
                                      for elemento in funciones_no_disponibles]

    return {elemento.horario for elemento in lista_funciones_pelicula if elemento.id not
            in lista_funciones_no_disponibles}


def personas_no_asisten(generador_personas: Generator, generador_reservas: Generator,
                        generador_funciones: Generator, fecha_inicio: str, fecha_termino: str):
    funciones_en_rango = [
        elemento for elemento in generador_funciones
        if fecha_entre_fechas(elemento.fecha, fecha_inicio, fecha_termino) == True]
    lista_id_funciones_en_rango = [
        elemento.id for elemento in funciones_en_rango]
    lista_reservas = [elemento for elemento in generador_reservas]
    lista_personas = [elemento for elemento in generador_personas]
    lista_id_personas = [elemento.id for elemento in lista_personas]

    diccionario_personas = {id_persona: [
        elemento.id_funcion for elemento in lista_reservas if elemento.id_persona == id_persona]
        for id_persona in lista_id_personas}

    id_personas_correctas = [elemento[0] for elemento in diccionario_personas.items() if any(
        id_funcion in lista_id_funciones_en_rango for id_funcion in elemento[1]) == False]
    personas_correctas = filter(
        lambda elemento: elemento.id in id_personas_correctas, lista_personas)
    return personas_correctas
