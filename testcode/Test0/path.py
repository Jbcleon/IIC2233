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
