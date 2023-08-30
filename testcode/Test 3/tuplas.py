from collections import namedtuple
# Una tupla es una estructura secuencial utitlizada para manejar datos de forma ordenada e inmutable
# Es decir, los datos de una tupla no peuden ser modificados pero se puede acceder a ellos

'''Ejemplo una tupla vacia'''

a = tuple()

'''Agrgando elementos en el momento de inicicalizarla'''
b = (1, 2, 3)
# print(b[0])

'''Par aun tupla de tamaño unos e debe incluir una coma alfinal'''
c = (0,)

'''Al momento de crear una tupla se pueden omitir los parentesis'''
tupla = 9, 'ola', 'chao'

# print(tupla[1])

'''No se puede agregar ni quitar elementos de una tupla
Pero si se tiene una lista dentro de una tupla esta si se puede modificar'''
##############################################################################

''' Desenpaquetamiento de elementos
    Las tuplas pueden ser desempaquetadas en variables individuales.
    Por ejemplo:
'''

tupla1 = (23, 45, 89, 0)
a, b, c, d = tupla1

# print(a)
'''
    Se puede utilizar SLICING en tuplas
    De la siguiente manera
    secuencia[inicio:término:pasos]
    Forma general de hacer slicing en Python:

    a[start:end]: retorna los elementos desde start hasta end - 1.
    a[start:]: retorna los elementos desde start hasta el final del arreglo.
    a[:end]: retorna los elementos desde el principio hasta end - 1.
    a[:]: crea una copia (shallow) del arreglo completo. Es decir, el arreglo retornado está en una nueva dirección de memoria, pero los elementos que están en este nuevo arreglo, hacen referencia a la dirección de memoria de los elementos del arreglo inicial.
    a[start:end:step]: retorna los elementos desde start hasta no pasar end, en pasos de a step.
    a[-1]: retorna el último elemento en el arreglo.
    a[-n:]: retorna los últimos n elementos en el arreglo.
    a[:-n]: retorna todos los elementos del arreglo menos los últimos n elementos.
'''


'''
    Named Tuplas: son estructuras que permiten definir campos para cada una de las posiciones en que han sido ingresados los datos
    Este tipo de tupla requiere definir un objeto con los nombres de los atributos que tendrá la tupla.
    Para poder hacer uso de esta estructura se requiere importar el módulo namedtuple desde la librería collections.
'''
# Se importa namedtuple desde collections

# Asignamos un nombre a la tupla (Register_type), y los nombres de los atributos que tendrá
Register = namedtuple('Register_type', ['RUT', 'name', 'age'])

# Instanciación e inicialización de la tupla
c1 = Register('13427974-5', 'Christian', 20)
c2 = Register('23066987-2', 'Dante', 5)

print(c1.RUT)
print(c2.age)

'''
    IMPORTANTE: Al igual que las tuplas, las named tuples son inmutables. ©ƒ∂ß@∑€®†¥¨ıøππππππøøøøøıııııııßßßß∂∂∂∂∂ƒƒƒƒ∫∫∫∫∫
'''
