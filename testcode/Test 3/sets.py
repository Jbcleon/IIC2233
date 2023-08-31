from collections import namedtuple
'''
    Los sets típicamente se utilizan para eliminar duplicados o para revisar si un elemento se encuentra en esta estructura o no, de forma eficiente. 
    Revisar si un elemento está o no está toma tiempo constante; es decir, el tiempo que se demora esta operación no depende de cuán grande es el conjunto.
    
    Los sets son implementados con set()
    
    
    Se puede crear un set a partir de una lista, pero si este contiene un elemento repetido se eliminará y solo dejará uno

'''
# Ejemplo
lista = ['ola', 'chao', '1', '1']
print(set(lista))
'''Esto printeará {'ola', 'chao', '1'} ya que el '1' estaba repetido'''

'''Para crear un set vacio se utiliza solo set()'''
# ejemplo
ola = set()
print(type(ola), '\n')

'''Los elemementos de un set puedes ser heterogenes es decir puede contener diferfentes tipos de variables'''

set_heterogeneo = {'ola', 4, 4.5, 'adios', 'adios', 4}
print(set_heterogeneo)
#############################################################################################
'''Diccionarios por compresión'''

Película = namedtuple("Pelicula", ["título", "director", "género"])
películas = [
    Película("Into the Woods", "Rob Marshall", "Aventura"),
    Película("American Sniper", "Clint Eastwood", "Acción"),
    Película("Birdman", "Alejandro González Inárritu", "Comedia"),
    Película("Boyhood", "Richard Linklater", "Drama"),
    Película("Taken", "Pierre Morel", "Acción"),
    Película("Taken 2", "Olivier Megaton", "Acción"),
    Película("Taken 3", "Olivier Megaton", "Acción"),
    Película("The Imitation Game", "Morten Tyldum", "Biografías"),
    Película("Gone Girl", "David Fincher", "Drama")
]

# set por compresión
directores_drama = {p.director for p in películas if p.género == 'Drama'}
print(directores_drama, '\n')
#############################################################################################

'''Operaciones sobre sets'''
'''¡Los sets no soportan ningún tipo de acceso de indexación'''


''' Add
    Se pueden agregar elementos a un set utilizando el método add
'''
# Ejemplo
set_1 = {'ola', 2}
set_1.add('0')
print(set_1, '\n')


''' Remove
    Se puede eliminar elementos de un set utilizando remove
'''
# ejemplo
set_1.remove(2)
print(set_1, '\n')


''' Discard
    Es un operación como remove pero que no resulta en un error si es que el elemento no se encuentra en el set
'''
# ejemlo

set_1.discard('ola')
set_1.discard('chao')

print(set_1, '\n')

#############################################################################################
''' Unión de conjuntos
    Sirve para obtener un nuevo conjunto que tenga todos los elementos de los conjuntos que se unen. 
    Esta operación no altera ninguno de los sets originales. Se utiliza el operador |.
'''
# ejemplo
set_0 = {'ola', 'chao', '1234', 1}
set_1 = {'adios'}

print(set_0 | set_1)

'''También se puede utitlizar union()'''
union = set_0.union(set_1)
print(union, '\n')

#############################################################################################

'''Intersseción de conjuntos
    Sirve para obtener un nuevo conjunto que tenga los elementos que están en todos los conjuntos que se intersectan
    Se utiliza el operador &
    '''
# ejemplo
set_0 = {'ola', 'chao', '1234', 1}
set_1 = {'adios', 'chao'}

print(set_0 & set_1)

'''También se puede utilizar intersection()'''
print(set_0.intersection(set_1))

#############################################################################################


''' Diferencia de conjuntos
    Sirve para obtener un nuevo conjunto que tenga los elementos que están en un conjunto, pero que no estén en otro.
    Se utiliza el operador -
'''
# ejemplo
set_a = {0, 1, 2, 3}
set_b = {2, 3, 4, 5}
set_difference_a_b = set_a - set_b
set_difference_b_a = set_b - set_a
print(set_difference_a_b)
print(set_difference_b_a)

'''Tambien se puede utilizar diference()'''

set_difference_a_b = set_a.difference(set_b)
set_difference_b_a = set_b.difference(set_a)
print(set_difference_a_b)
print(set_difference_b_a, '\n')


#############################################################################################
''' Diferencia simpetrica de conjuntos
    Sirve para obtener un nuevo conjunto de objetos que están en un conjunto o en el otro, pero no en ambos. 
    Esta operación no altera ninguno de los sets originales. Se ocupa el operador ^.

'''
# ejemplo
set_a = {0, 1, 2, 3}
set_b = {2, 3, 4, 5}
set_sym_difference = set_a ^ set_b
print(set_sym_difference)
