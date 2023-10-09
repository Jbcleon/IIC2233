import json


class Pizza:
    def __init__(self, nombre, ingredientes, *args, **kwargs):
        self.nombre = nombre
        self.ingredientes = ingredientes

    def __repr__(self):
        return self.nombre

    def __str__(self):
        return 'Pizza: {} \nIngredientes:{}'.format(self.nombre, self.ingredientes)


def filtrar_comestibles(diccionario):
    with open('comestibles.json') as archivo_json:
        comestibles = json.load(archivo_json)
        ingredientes = diccionario["ingredientes"]
        eliminar = []
        for ingrediente in ingredientes:
            if ingrediente not in comestibles:
                eliminar.append(ingrediente)

        for eliminado in eliminar:
            diccionario["ingredientes"].remove(eliminado)
        diccionario["ingredientes"] = list(set(diccionario["ingredientes"]))

    # Aquí deberás cargar la lista de comestibles y quitar del atributo
    # correspondiente aquellos elementos que no lo sean
    return Pizza(**diccionario)


# Carga las pizzas del archivo pizzeria.json que está dentro de data
with open('pizzeria.json') as archivo_json:
    datos = json.load(archivo_json)
    pizzas = []
    for dato in datos:
        pizza = filtrar_comestibles(dato)
        pizzas.append(pizza)


# y finalmente imprime la lista de pizzas usando f-strings
for pizza in pizzas:
    print(pizza)
