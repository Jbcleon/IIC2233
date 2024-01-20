
from PyQt6.QtGui import QColor
from backend.funciones_backend import leer_archivo_laberinto

# No modificar

ANCHO_LABERINTO = 16
LARGO_LABERINTO = 16


DURACION_NIVEL_INICIAL = 120
VELOCIDAD_LOBO = 5
PONDERADOR_LABERINTO_1 = 1
PONDERADOR_LABERINTO_2 = 0.9
PONDERADOR_LABERINTO_3 = 0.8
PUNTAJE_LOBO = 3
CANTIDAD_VIDAS = 3
VELOCIDAD_CONEJO = 10
VELOCIDAD_ZANAHORIA = 8

TIEMPO_BOMBA = 5
PUNTAJE_INF = 350


VELOCIDAD_LOBO_1 = VELOCIDAD_LOBO/PONDERADOR_LABERINTO_1
VELOCIDAD_LOBO_2 = VELOCIDAD_LOBO_1/PONDERADOR_LABERINTO_2
VELOCIDAD_LOBO_3 = VELOCIDAD_LOBO_2/PONDERADOR_LABERINTO_3


TIEMPO_LOBO_1 = int((1/VELOCIDAD_LOBO_1)*1000)
TIEMPO_LOBO_2 = int((1/VELOCIDAD_LOBO_2)*1000)
TIEMPO_LOBO_3 = int((1/VELOCIDAD_LOBO_3)*1000)

DURACION_NIVEL_2 = int(DURACION_NIVEL_INICIAL*PONDERADOR_LABERINTO_2)
DURACION_NIVEL_3 = int(DURACION_NIVEL_2*PONDERADOR_LABERINTO_3)
# Agregue los parámetros necesarios
ANCHO_INVENTARIO = 5
LARGO_INVENTARIO = 2
TAMANO_PERSONAJES = 50
TAMANO_CANON = 45
TAMANO_ZANAHORIA = 45
TIEMPO_MOVIMIENTO_CONEJO = int((1/VELOCIDAD_CONEJO)*1000)
TIEMPO_MOVIMIENTO_ZANAHORIA = int((1/VELOCIDAD_ZANAHORIA)*1000)


'''Colores para interfaces gráficas'''
COLOR_FONDO = (255, 224, 237, 255)
COLOR_ROSADO_FUERTE = (246, 0, 226, 255)
COLOR_ROSADO_SUAVE = (255, 127, 249, 255)
COLOR_ROSADO_LETRAS_JUEGO = (255, 84, 175, 255)
COLOR_FONDO_INVENTARIO = (255, 196, 230, 255)
COLOR_BORDE_BOTONES_JUEGO = (255, 92, 247, 255)

R, G, B, A = COLOR_FONDO
RGBA_COLOR_FONDO = QColor(R, G, B, A)
COLOR_FONDO_STR = f'''rgba( {RGBA_COLOR_FONDO.red()}, 
                        {RGBA_COLOR_FONDO.green()}, 
                        {RGBA_COLOR_FONDO.blue()}, 
                        {RGBA_COLOR_FONDO.alpha()})'''

R, G, B, A = COLOR_ROSADO_FUERTE
RGBA_COLOR_ROSADO_FUERTE = QColor(R, G, B, A)
COLOR_ROSADO_FUERTE_STR = f'''rgba( {RGBA_COLOR_ROSADO_FUERTE.red()}, 
                        {RGBA_COLOR_ROSADO_FUERTE.green()}, 
                        {RGBA_COLOR_ROSADO_FUERTE.blue()}, 
                        {RGBA_COLOR_ROSADO_FUERTE.alpha()})'''
R, G, B, A = COLOR_ROSADO_SUAVE
RGBA_COLOR_ROSADO_SUAVE = QColor(R, G, B, A)
COLOR_ROSADO_SUAVE_STR = f'''rgba( {RGBA_COLOR_ROSADO_SUAVE.red()}, 
                        {RGBA_COLOR_ROSADO_SUAVE.green()}, 
                        {RGBA_COLOR_ROSADO_SUAVE.blue()}, 
                        {RGBA_COLOR_ROSADO_SUAVE.alpha()})'''

R, G, B, A = COLOR_ROSADO_LETRAS_JUEGO
RGBA_COLOR_ROSADO_LETRAS_JUEGO = QColor(R, G, B, A)
COLOR_ROSADO_LETRAS_JUEGO_STR = f'''rgba( {RGBA_COLOR_ROSADO_LETRAS_JUEGO.red()}, 
                        {RGBA_COLOR_ROSADO_LETRAS_JUEGO.green()}, 
                        {RGBA_COLOR_ROSADO_LETRAS_JUEGO.blue()}, 
                        {RGBA_COLOR_ROSADO_LETRAS_JUEGO.alpha()})'''

R, G, B, A = COLOR_FONDO_INVENTARIO
RGBA_COLOR_FONDO_INVENTARIO = QColor(R, G, B, A)
COLOR_FONDO_INVENTARIO_STR = f'''rgba( {RGBA_COLOR_FONDO_INVENTARIO.red()}, 
                        {RGBA_COLOR_FONDO_INVENTARIO.green()}, 
                        {RGBA_COLOR_FONDO_INVENTARIO.blue()}, 
                        {RGBA_COLOR_FONDO_INVENTARIO.alpha()})'''

R, G, B, A = COLOR_BORDE_BOTONES_JUEGO
RGBA_COLOR_BORDE_BOTONES_JUEGO = QColor(R, G, B, A)
COLOR_BORDE_BOTONES_JUEGO_STR = f'''rgba( {RGBA_COLOR_BORDE_BOTONES_JUEGO.red()}, 
                        {RGBA_COLOR_BORDE_BOTONES_JUEGO.green()}, 
                        {RGBA_COLOR_BORDE_BOTONES_JUEGO.blue()}, 
                        {RGBA_COLOR_BORDE_BOTONES_JUEGO.alpha()})'''

REGLAS_USUARIO = {1: 'Debe ser alfanumérico',
                  2: 'Debe contener entre 3 a 16 caracteres inclusive',
                  3: 'Debe contener al menos una mayúscula',
                  4: 'Debe contener al menos un número'}

'''Se define el tamano de cada ventana'''

TAMANO_VENTANA_INICIO = (800, 800)
TAMANO_VENTANA_JUEGO = (1000, 800)
TAMANO_MENU = (800, 200)
TAMANO_LABERINTO = (800, 800)


'''Se crean los tableros como lista de listas'''
TABLERO_1 = leer_archivo_laberinto('tablero_1.txt')
TABLERO_2 = leer_archivo_laberinto('tablero_2.txt')
TABLERO_3 = leer_archivo_laberinto('tablero_3.txt')

'''Se define la ruta de los sprites'''
PATH_SPRITES = ['assets', 'sprites']
PATH_SONIDOS = ['assets', 'sonidos']

SPRITES_CONEJO = {'derecha': ['conejo_derecha_1.png',
                              'conejo_derecha_2.png',
                              'conejo_derecha_3.png',
                              ],
                  'izquierda': ['conejo_izquierda_1.png',
                                'conejo_izquierda_2.png',
                                'conejo_izquierda_3.png',

                                ],
                  'arriba': ['conejo_arriba_1.png',
                             'conejo_arriba_2.png',
                             'conejo_arriba_3.png',

                             ],
                  'abajo': ['conejo_abajo_1.png',
                            'conejo_abajo_2.png',
                            'conejo_abajo_3.png']
                  }

SPRITES_LOBO_VERTICAL = {'arriba': ['lobo_vertical_arriba_1.png',
                                    'lobo_vertical_arriba_2.png',
                                    'lobo_vertical_arriba_3.png'],
                         'abajo': ['lobo_vertical_abajo_1.png',
                                   'lobo_vertical_abajo_2.png',
                                   'lobo_vertical_abajo_3.png']
                         }
SPRITES_LOBO_HORIZONTAL = {'derecha': ['lobo_horizontal_derecha_1.png',
                                       'lobo_horizontal_derecha_2.png',
                                       'lobo_horizontal_derecha_3.png'],
                           'izquierda': ['lobo_horizontal_izquierda_1.png',
                                         'lobo_horizontal_izquierda_2.png',
                                         'lobo_horizontal_izquierda_3.png']}

TIPO_CANONES = ['CU', 'CD', 'CL', 'CR']
TIPO_BOMBAS = ['BM', 'BC']
TIPO_ZANAHORIAS = ['ZU', 'ZD', 'ZL', 'ZR']
TIPO_LOBOS = ['LV', 'LH']
ELEMENTOS_SIN_INSTANCIA = ['P', 'E', '-', 'S']
ENEMIGOS_CONEJO = ['LV', 'LH', 'Z', 'ZU', 'ZD', 'ZL', 'ZR']
