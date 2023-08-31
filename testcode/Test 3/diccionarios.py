from string import ascii_lowercase as letras
from collections import defaultdict

'''
    En Python, los diccionarios están implementados por la clase dict. 
    La notación para describir un diccionario es mediante llaves ({}), y cada par llave-valor se asocia con ': '
    
    
    Un diccionario es una estructura de datos no secuencial y mutable que permite asociar pares de elementos mediante la relación llave-valor. 
    Al diccionario se le consulta por una llave y retorna su valor asociado. La llave y el valor (key-value) pueden tener distinto tipo en un diccionario.
'''

# Ejemplo
diccionario = {'Chile': 'Peso', 'España': 'Euro'}
# En este caso los keyvalue son Chile, España

''' De esta manera se puede acceder a un dato del diccionario'''
print(diccionario['Chile'])

'''Tambien se puede utilizar el método ((( get ))) que posee la clase diccionario, este método requiere dos parámetros, La llave buscada y un valor en caso de que la llave
no exista'''

# Ejemplo

print(diccionario.get('Chile', 'No tiene moneda'))
print(diccionario.get('Argentina', 'No tiene moneda'))

'''Los diccionarios son mutables es decir se pueden modificar sus valores'''
# Existen dos casos
# Si la llave dentro de los corchetes no exite, esta se agrega al diccionario con el valor asignado

print(diccionario)
diccionario['Perú'] = 'Peso'
print(diccionario)
print('Ahora que existe se puede modificar')
diccionario['Perú'] = 'Aves'
print(diccionario, '\n')


''' Se puede eliminar items del diccionario utilizando la sentencia del de la siguiente manera
    del diccionario['Nombre keyvalue' ]
'''
# ejemplos
print(diccionario)
del diccionario['Perú']
print(diccionario, '\n')


'''Se puede comprobar si existe una keyvalue en el diccionaario utilizando in de la siguiente manera
    'keyvalue' in diccionario y esto retorna True o False
    '''

print('Chile' in diccionario, '\n')


'''
    No todo elemento puede ser usado como llave en un diccionario. El primer requisito es que las llaves deben ser únicas (no pueden repetirse), de lo contrario podría pasar que dos valores queden asociados a la misma llave. El segundo requisito es que la llave debe ser hasheable, es decir, que se le pueda entregar a la función de hash.

    Un objeto es hasheable si:

    1) Implementa el método __hash__. Este método retorna un entero, y sirve de entrada para la función de hash de la tabla de hash.
    2) El valor que retorna __hash__ no cambia durante el ciclo de vida del objeto.
    3) Implementa el método __eq__. Este método compara dos objetos y retorna True si éstos deben ser considerados iguales.
    4) Si dos objetos son iguales según el método __eq__, entonces el valor que retorna __hash__ debe ser el mismo. No es necesario que esto se cumpla al revés.
'''

hello_1 = "Hello world"
hello_2 = "Hello world"

print(f"Hash de hello_1: {hash(hello_1)}")
print(f"Hash de hello_2: {hash(hello_2)}")
print(f"¿Son iguales? {hello_1 == hello_2}")
print(f"¿Son el mismo objeto? {hello_1 is hello_2}\n")

'''Notar que una tupla es hasheable sólo si todos los valores que contiene son hasheables. Por ejemplo, una tupla que contiene una lista en su interior no es hasheable.'''

'''Podemos ver que los objetos de clases personalizadas son hasheables incluso si almacenan valores no hasheables en alguno de sus atributos:
Esto ocurre por que en instancias el valor del hash no depende de los valores de los atributos de la instancia

'''


#########################################################################
'''Métodos útiles en diccionarios

    
    
    1) keys() nos retorna una lista con todas las keys del diccionario
    2) values() nos retorna una lista con todas los valores del diccionario
    3) items() nos retorna una lista con los pares (keyvalue y value) del diccionario. Cada par corresponde a una tupla de la forma (keyvalue,value)

'''
print(diccionario.keys())  # una lista con todas las llaves
print(diccionario.values())  # una lista con todos los valores
print(diccionario.items())  # una lista con tuplas de pares llave-valor

for k, v in diccionario.items():
    print(f'Pais: {k} Moneda: {v}\n')


''' Diccionarios por comprensión
    De forma similar a otras estructuras, en Python es posible definir diccionarios por comprensión. 
    Esto permite escribir y crear diccionarios a partir de un concepto estructurado. 
    Permite también el uso de filtrado dentro de éste.'''

# Ejemplo
numero_por_letra = {letras[i].upper(): i+1 for i in range(len(letras))}
print(numero_por_letra, '\n')

numero_por_vocales = {
    letras[i].upper(): i+1 for i in range(len(letras)) if letras[i] in 'aeiou'
}
print(numero_por_vocales, '\n')


'''Los defaultdict son diccinarios que nso permiten aignar un valor por defecto a cada key con la que se llame al diccionario

por ejemplo se puede pasar a defaultdict el callable int que por defecto retorna (0)

'''
msg = 'supercalifragilisticoespialidoso'
vocales = defaultdict(int)
for letra in msg:
    if letra not in 'aeiou':  # Revisa si la letra es una vocal
        continue

    vocales[letra.upper()] += 1  # si ya existe, agrega una cuenta mas

print(vocales)
