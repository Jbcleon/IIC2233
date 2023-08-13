import os
# Un path es la dirección de un directorio o archivo dentro de esta jerarquía.
# Path relativo


# Path relativo

path_relativo = 'testcode/Test0/data/archivo.txt'

with open(path_relativo, 'rt') as archivo:
    lineas = archivo.readlines()

# print(lineas)


# Podemos usar la función `splitext` para separar la extension del resto del nombre de archivo
path1 = '/carpeta1/carpeta2/imagen.jpg'

dirname1 = os.path.dirname(path1)
basename1 = os.path.basename(path1)

# print(f'path: {path1}')
# print(f'dirname: {dirname1}')
# print(f'basename: {basename1}')

nombre_sin_extension, extension = os.path.splitext(basename1)
# print(nombre_sin_extension)
# print(extension)


path = 'testcode/Test0/data/archivo_de_texto.jpg'

with open(path, 'w') as f:
    f.writelines(['linea 1\n', 'linea 2\n', 'linea 3\n'])


# Creación de rutas para no tener problemas de compatibilidad dentre sist. operativos
path = os.path.join('testcode', 'Test0', 'data')
# print(path)

# Podemos ver los contenidos de que posee una carpeta, escribiendo su ruta con os.path.join
lista_de_contenidos = os.listdir(os.path.join('testcode', 'Test0', 'data'))
# print(lista_de_contenidos)
# notamos que hay una carpeta gato
lista_de_contenidos = os.listdir(
    os.path.join('testcode', 'Test0', 'data', 'gato'))
# print(lista_de_contenidos)


ruta = os.path.join('testcode', 'Test0', 'data', 'gato')

lista_de_contenidos = os.listdir(ruta)
# print(lista_de_contenidos)


ruta_juego_1 = os.path.join('testcode', 'Test0', 'data', 'gato', 'juego_1.txt')
with open(ruta_juego_1, 'rt') as archivo:
    lineas = archivo.readlines()

tablero = []
for linea in lineas:
    fila = linea.strip().split(',')
    tablero.append(fila)
# print(tablero)

tablero[2][2] = 'O'

# Para guardar el tablero en otro archivo
ruta_juego_2 = os.path.join('testcode', 'Test0', 'data', 'gato', 'juego_2.txt')

with open(ruta_juego_2, 'wt') as archivo:
    for fila in tablero:
        fila_en_texto = ','.join(fila)+'\n'
        archivo.write(fila_en_texto)
