################################################################################################################################################################################################################################
'''
    Función lambda
    
    lambda <parámetros>: <valor a retornar>. En estas funciones no se necesita la sentencia return,
    puesto que la operación que se coloca a la derecha de los dos puntos (:) es el valor que se devolverá.
'''


# sucesor=lambda x: x+1


'''
    Función map
    
    map recibe como parámetros una función y al menos un iterable. Retorna un generador que resulta de aplicar la función sobre cada elemento del iterable. 
    Es así como map(f, iterable) es equivalente a (f(x) for x in iterable).
'''


strings = ['Señores pasajeros', 'Disculpen',
           'mi', 'IntencIÓN', 'no', 'Es', 'MolEstar']
mapeo = map(lambda x: x.lower(), strings)

for i in mapeo:
    print(i)
