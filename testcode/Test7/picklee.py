from pickle import dumps, loads, dump, load

lista = [1, 2, 3, 4]
print(lista, '\n')
lista_serializada = dumps(lista)
print(lista_serializada, '\n')

lista_deserializada = loads(lista_serializada)
print(lista_deserializada, '\n')
print('####################################################################################################')
# dump guarda un archivo con el objeto serializada
# load deserializa un objeto almacenado en  un archivo


class Perro:
    def __init__(self, nombre) -> None:
        self.nombre = nombre

    def __getstate__(self):
        nuevo = self.__dict__.copy()
        nuevo.update({'nombre': 'Carevaneta'})
        return nuevo


original = Perro('caretroll')
serializado = dumps(original)
deserializado = loads(serializado)
print(original.nombre, '\n')
print(deserializado.nombre)
