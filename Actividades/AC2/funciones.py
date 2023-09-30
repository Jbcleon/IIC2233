from copy import copy
from collections import defaultdict
from functools import reduce
from itertools import product
from typing import Generator

from parametros import RUTA_PELICULAS, RUTA_GENEROS
from utilidades import (
    Pelicula, Genero, obtener_unicos, imprimir_peliculas,
    imprimir_generos, imprimir_peliculas_genero
)


# ----------------------------------------------------------------------------
# Parte 1: Cargar dataset
# ----------------------------------------------------------------------------

def cargar_peliculas(ruta: str) -> Generator:
    with open(ruta, 'rt') as archivo:
        next(archivo)
        for i in archivo:
            fila = i.strip().split(',')
            id_, titulo, director, año_estreno, rating_promedio = fila

            pelicula = Pelicula(int(id_), titulo, director,
                                int(año_estreno), float(rating_promedio))
            yield pelicula


def cargar_generos(ruta: str) -> Generator:
    with open(ruta, 'rt') as archivo:
        next(archivo)
        for i in archivo:
            fila = i.strip().split(',')
            genero, id_pelicula = fila
            instancia = Genero(genero, int(id_pelicula))
            yield instancia


# ----------------------------------------------------------------------------
# Parte 2: Consultas sobre generadores
# ----------------------------------------------------------------------------

def obtener_directores(generador_peliculas: Generator) -> set:
    directores = map(lambda x: x.director, generador_peliculas)
    return obtener_unicos(directores)


def obtener_str_titulos(generador_peliculas: Generator) -> str:
    _exhausted = object()  # https://www.delftstack.com/es/howto/python/python-check-if-generator-is-empty/ comprobar si el generador está vacío
    primero = next(generador_peliculas, _exhausted)
    if primero is _exhausted:
        return ''

    titulos = reduce(lambda x, y: f'{x}, {y.titulo}',
                     generador_peliculas, primero.titulo)
    return titulos


def filtrar_peliculas(
    generador_peliculas: Generator,
    director: str | None = None,
    rating_min: float | None = None,
    rating_max: float | None = None
) -> filter:
    if director != None:
        filtrada = filter(lambda x: x.director ==
                          director, generador_peliculas)
        if rating_min != None:
            filtrada = filter(lambda x: x.rating >= rating_min, filtrada)

        if rating_max != None:
            filtrada = filter(lambda x: x.rating <= rating_max, filtrada)
        return filtrada

    if rating_min != None:
        filtrada = filter(lambda x: x.rating >=
                          rating_min, generador_peliculas)
        if director != None:
            filtrada = filter(lambda x: x.director ==
                              director, filtrada)
        if rating_max != None:
            filtrada = filter(lambda x: x.rating <= rating_max, filtrada)
        return filtrada
    if rating_max != None:
        filtrada = filter(lambda x: x.rating <=
                          rating_max, generador_peliculas)
        if director != None:
            filtrada = filter(lambda x: x.director ==
                              director, filtrada)
        if rating_min != None:
            filtrada = filter(lambda x: x.rating >= rating_min, filtrada)
        return filtrada


def filtrar_peliculas_por_genero(
    generador_peliculas: Generator,
    generador_generos: Generator,
    genero: str | None = None
) -> Generator:
    producto = product(generador_peliculas, generador_generos)
    if genero != None:
        filtradas = filter(
            lambda x: x[0].id_pelicula == x[1].id_pelicula and x[1].genero == genero, producto)
        return filtradas

    else:
        filtradas = filter(
            lambda x: x[0].id_pelicula == x[1].id_pelicula, producto)
        return filtradas


# ----------------------------------------------------------------------------
# Parte 3: Iterables
# ----------------------------------------------------------------------------


class DCCMax:
    def __init__(self, peliculas: list) -> None:
        self.peliculas = peliculas

    def __iter__(self):
        return IteradorDCCMax(self.peliculas)


class IteradorDCCMax:
    def __init__(self, iterable_peliculas: list) -> None:
        self.peliculas = copy(iterable_peliculas)

    def __iter__(self):
        return self

    def __next__(self) -> tuple:
        if not self.peliculas:
            raise StopIteration()
        else:
            self.peliculas.sort(key=lambda x: (x.estreno, -x.rating))
            valor = self.peliculas.pop(0)
            return valor


if __name__ == '__main__':
    print('> Cargar películas:')
    imprimir_peliculas(cargar_peliculas(RUTA_PELICULAS))
    print()

    print('> Cargar géneros')
    imprimir_generos(cargar_generos(RUTA_GENEROS), 5)
    print()

    print('> Obtener directores:')
    generador_peliculas = cargar_peliculas(RUTA_PELICULAS)
    print(list(obtener_directores(generador_peliculas)))
    print()

    print('> Obtener string títulos')
    generador_peliculas = cargar_peliculas(RUTA_PELICULAS)
    print(obtener_str_titulos(generador_peliculas))
    print()

    print('> Filtrar películas (por director):')
    generador_peliculas = cargar_peliculas(RUTA_PELICULAS)
    imprimir_peliculas(filtrar_peliculas(
        generador_peliculas, director='Christopher Nolan'
    ))
    print('\n> Filtrar películas (rating min):')
    generador_peliculas = cargar_peliculas(RUTA_PELICULAS)
    imprimir_peliculas(filtrar_peliculas(generador_peliculas, rating_min=9.1))
    print('\n> Filtrar películas (rating max):')
    generador_peliculas = cargar_peliculas(RUTA_PELICULAS)
    imprimir_peliculas(filtrar_peliculas(generador_peliculas, rating_max=8.7))
    print()

    print('> Filtrar películas por género')
    generador_peliculas = cargar_peliculas(RUTA_PELICULAS)
    generador_generos = cargar_generos(RUTA_GENEROS)
    imprimir_peliculas_genero(filtrar_peliculas_por_genero(
        generador_peliculas, generador_generos, 'Biography'
    ))
    print()

    print('> DCC Max')
    for (estreno, pelis) in DCCMax(list(cargar_peliculas(RUTA_PELICULAS))):
        print(f'\n{estreno:^80}\n')
        imprimir_peliculas(pelis)
