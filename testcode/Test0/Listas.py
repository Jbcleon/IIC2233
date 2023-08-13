lista = list()
lista.append(1)
print(lista)
lista.append(2)  # Agrega un elemento al final de la lista con append
print(lista)


lista2 = [3, 4, 5]
# Se puede agregar una lista al final de otra con extend
lista.extend(lista2)
print(lista)

bandas = ['Radiohead', 'City and Colour', 'toe']
print(bandas)

nuevas_bandas = ['Young the Giant', 'Portugal. The Man', 'Twenty One Pilots']
bandas.extend(nuevas_bandas)
print(bandas)


# Se puede insertar un valor a una lista en un índice específico con insert
lista.insert(2, 6)
print(lista)

print(bandas)
bandas.insert(2, 'Of Monsters and Men')
print(bandas)
# Listas por comprensión

# A partir de la lista bandas, se puede crea runa lista con el largo de cada uno de los nombre de cada banda en la lista bandas

# Se puede utilizar
largo_de_bandas1 = [len(banda) for banda in bandas]
print(largo_de_bandas1)

# o tambien
largo_de_bandas2 = list()
for nombre in bandas:
    largo_de_bandas2.append(len(nombre))
print(largo_de_bandas2)

# Tambien se puede utilizar if en las listas por comprensión para filtrar los elementos que se agregan a la lista
# Por ejemplo si solo queremos agregar los elementos que posean un largo menor a 10 caracteres
bandas_largo_menor_a_10 = [banda for banda in bandas if len(banda) < 10]
print(bandas_largo_menor_a_10)
