# Tarea 1: DCChexxploding 💥♟️
## Consideraciones generales 
### Cosas implementadas y no implementadas :white_check_mark: :x:
- ❌ si **NO** completaste lo pedido
- ✅ si completaste **correctamente** lo pedido
- 🟠 si el item está **incompleto** o tiene algunos errores

## Funcionalidades: (70%)
### ✅ clase PiezaExplosiva
- ✅ método ```verificar_alcance```
### ✅ clase Tablero
- ✅ método ```desglose``` 
- ✅ método ```peones_invalidos``` : En este método se utiliza la función ```revisar_vecinos``` del módulo funciones
- ✅ método ```piezas_explosivas_invalidas```: En este método se utiliza la función ```revisar_alcance``` del módulo funciones
- ✅ método ```tablero_transformado``` : En este método se utiliza la función ```crear_pieza_explosiva``` del módulo funciones
- ✅ método ```celdas_afectadas```: En esté método se utiliza la función ```comprobar_celdas_afectadas```del módulo funciones.
- ✅ método ```limpiar```
- ✅ método ```reemplazar```: Este método utiliza las funciones ```buscar_por_nombre_tablero``` y ```crear_tablero_reemplazo``` del módulo funciones.
- ✅ método ```solucionar```: Este método utiliza la función ```tablero_solucionado``` del módulo funciones.



## Menú: 18 pts (30%)
En el archivo ```main.py``` está implementado el ménu. Se espera que se ingrese un nombre_usuario y nombre_tablero a la hora de ejecutar el archivo main.py de la siguiente manera ```[ pyton3 (Tu nombre) (Nombre del tablero)]```. 

- ✅ Se comprueba que el nombre de usuario debe tener, al menos, 4 caracteres y solo debe contener letras del alfabeto y que el nombre del tablero debe existir en la base de datos. 
- Si alguna de esta condiciones no se cumple se imprime el mensaje correspondiente y no se ejecuta el menú.
-----

1.✅ Opción 1 ```Mostrar tablero``` : Esta opción utiliza la función ```imprimir_tablero``` del módulo imprimir_tablero. 

2.✅ Opción 2 ```Limpiar tablero```: Esta opción llama al método limpiar() del objeto Tablero

3.✅ Opción 3 ```Solucionar tablero```: Esta opción llama al método solucionar() del objeto Tablero y tambien hace uso de la función ```imprimir_tablero``` del módulo imprimir_tablero.

4.✅ Opción 4 ```Salir del programa```: Con esta opción se termina el ciclo y se cierra el menú





##### ✅ Consola
##### ✅ Menú de Acciones
##### ✅ Modularización
##### ✅ PEP8


## Ejecución :computer:
El módulo principal de la tarea a ejecutar es el menú  ```main.py```. Además si quiere agregar un tablero nuevo  debe modificar el archivo
1. ```tableros.txt``` en ```T1\tableros.txt```
Siguiendo el formato que se presenta en los tableros de ejemplo
2. Y los principales archivos son ```tablero.py``` , ```funciones.py``` , ```clases.py``` ya que son la base para que el código funcione.


## Librerías :books:
-----
### Librerías externas utilizadas
La lista de librerías externas que utilicé fue la siguiente:

1. ```copy```: ```deepcopy```
2. ```abc```: ```ABC, abstractmethod``` 

-----
### Librerías propias


1. ```funciones```: Contiene a ```revisar_vecinos```, ```revisas_alcance```, ```crear_pieza_explosiva```,```obtener_informacion_tableros```,```buscar_por_nombre_tablero```,```crear_tablero_reemplazo```, ```comprobar_celdas_afectadas```,```puedan_cumplir_regla_1```,```cumplen_regla_3```,```cumplen_regla_1```,```celdas_afectadas_total```,```tablero_solucionado```,```mostrar_opciones_menu```,```opcion_invalida```, y fue creada para contener las funciones que son implementadas dentro de los métodos de la clase Tablero. Dentro de esta librería se importan clases( DiagonalesTotales, CeldasAfectadasHorizontal, CeldasAfectadasVertical, CeldasAfectadasReina) de la librería clases. Y se importa la clase PiezaExplosiva del archivo pieza_explosiva.
2. ```clases```: Hecha para contener clases que fueron implementadas en la librería funciones. Contiene SuperClase ```ContarDiagonal``` de la cual heredan ```ContarDiagonalSuperior``` y ```ContarDiagonalInferior``` y de estas dos hereda ```DiagonalesTotales```. También contiene la SuperClase ```CeldasAdectadas``` de la cual heredan ```CeldasAfectadasHorizontal```, ```CeldasAfectadasVertical``` y de estas dos hereda ```CeldasAfectadasReina```
-----
## Supuestos y consideraciones adicionales :thinking:
Los supuestos que realicé durante la tarea son los siguientes:

1. Que no se pueda ingresar al menú sin no ingresar nombre y nombre tablero al momento en la terminal
2. La opción solucionar en el menú, utiliza la función imprimir_tablero y muestra el tablero solucionado
## Referencias de código externo :book:
No usé

## Descuentos
La guía de descuentos se encuentra [link](https://github.com/IIC2233/Syllabus/blob/main/Tareas/Bases%20Generales%20de%20Tareas%20-%20IIC2233.pdf).