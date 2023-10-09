import json
import os
import pickle
import random


CARATTERISTICAS_CAMMINO = os.path.join('caratteristicas.json')
OPERAS_CAMMINO = os.path.join('operas.json')


class Obra:
    """
    Clase para las Obras de Antonini Da Ossa
    """

    def __init__(self, nome=None, autore=None, anno=None, posto=None,
                 stile=None, descrizione=None):

        self.nome = nome
        self.autore = autore
        self.anno = anno
        self.posto = posto
        self.stile = stile
        self.descrizione = descrizione

    def __getstate__(self):
        """
        Serializa las obras, agregando el atributo 'messaggio' al diccionario.
        """
        nueva = self.__dict__.copy()
        nueva['messaggio'] = ' '.join(random.sample(self.descrizione, 3))
        return nueva


def cargar_obras(ruta_obras):
    """

    Funcion que carga las obras con las características pedidas,
    y luego entrega la lista de Obras.
    :param ruta_obras: Path de archivo de obras a cargar

    NOTA: DEBE USARSE la funcion obras_hook() como
     object hook para hacer el filtrado
    """
    obras = []
    with open(ruta_obras) as datos:
        datos_obras = json.load(datos)
        for dato_obra in datos_obras:
            filtrado = obras_hook(dato_obra)
            obras.append(filtrado[0])
    return obras


def obras_hook(dict_obras):
    """
    Object hook que hace los objetos de la clase Obra y los añade a una lista.
    HINT: Utilizar aquí el archivo caratteristicas ;)
    """
    with open(CARATTERISTICAS_CAMMINO) as datos:
        caractacteristicas = json.load(datos)
    atributos = {}
    for caracteristica in caractacteristicas:
        atributos[caracteristica] = dict_obras[caracteristica]
    return [Obra(**atributos)]


def generar_mensaje(lista_obras):
    """
    Serializa las obras y las guarda en archivos
    :param lista_obras: Lista de objetos de tipo obra cargados.
    """
    for obra in lista_obras:
        with open(os.path.join('Obras', f'{obra.nome}-{obra.autore}.opera'), 'wb') as file:
            pickle.dump(obra, file)


obras = cargar_obras(OPERAS_CAMMINO)

generar_mensaje(obras)
