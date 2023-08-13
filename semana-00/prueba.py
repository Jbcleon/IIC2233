path = 'semana-00/data/archivo_de_texto.jpg'

with open(path, 'w') as f:
    f.writelines(['linea 1\n', 'linea 2\n', 'linea 3\n'])

# Path relativo

path_relativo = 'semana-00/data/archivo.txt'

with open(path_relativo, 'rt') as archivo:
    lineas = archivo.readlines()

print(lineas)
