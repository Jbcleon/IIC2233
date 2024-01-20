# Tarea 3: DCCine 🎬🎥




### Cosas implementadas y no implementadas :white_check_mark: :x:

- ❌ si **NO** completaste lo pedido
- ✅ si completaste **correctamente** lo pedido
- 🟠 si el item está **incompleto** o tiene algunos errores


#  Programación funcional
## ✅ Utiliza 1 generador
| Función implementada | Confirmación | Detalles función |
|:---------:|:---------:|:---------:|
| <center>*peliculas_genero*</center> | <center> ✅ </center> | Utilizo un filter() con un lambda para el genero dado.|
| <center>*personas_mayores*</center> | <center> ✅ </center> | Utilizo un filter() con un lambda con la edad dada.|
| <center>*funciones_fecha*</center> | <center> ✅ </center> | Mediante slicing en el string fecha, los ajusto para que sea de la forma DD-MM-YY, me die cuenta que también se podía realizar con date time. Luego utitlizo un filter() con lambda de la fecha dada.|
| <center>*titulo_mas_largo*</center> | <center> ✅ </center> | Utilizo enumerate() (Creo que estaba permitido según la issue de librerías permitidas) para tener en cuenta las posiciones, este método genera tuplas que al consultar me dijeron que estaba permitido, luego mediante un reduce() y una función creada del módulo funciones.py, ```comparacion_titulo_mas_largo``` se obtiene una tupla con el titulo y posición.|
| <center>*normalizar_fechas*</center> | <center> ✅ </center> | Se utiliza map() con la funcion ```cambiar_fecha``` del modulo funciones.py|
| <center>*personas_reservas*</center> | <center> ✅ </center> |Se retorna un set generado por compresión con los id correspondientes.|
| <center>*peliculas_en_base_al_rating*</center> | <center> ✅ </center> | Se utliza un filter() y un lambda según con solicitado.|
| <center>*mejores_peliculas*</center> | <center> ✅ </center> |Se crea una lista por compresión a partir del generador, y luego dependiendo de los elementos que contenga se retorna un generador o primero se realiza un sort según el id y luego un sort inverso según en rating. Y se utiliza slicing sobre la lista para retornar solo 20 elementos. |
| <center>*pelicula_genero_mayor_rating*</center> | <center> ✅ </center> | Se utliza filter(), lista por compresión y reduce para retornar lo solicitado. |

## ✅ Utiliza 2 generadores
| Función implementada | Confirmación | Detalles función |
|:---------:|:---------:|:---------:|
| <center>*fechas_funciones_pelicula*</center> | <center> ✅ </center> | Se utiliza filter(), listas por compresión, se retornan generadores según lo solicitado.|
| <center>*genero_mas_transmitido*</center> | <center> ✅ </center> | Se ajusta la fecha para que sea de la forma "DD-MM-YY" se tutliza filter(), listas por compresión, map() y la función ```Counter``` del módulo ```collections``` y finalmente un reduce() de ```functools``` |
| <center>*id_funciones_genero*</center> | <center> ✅ </center> |Se utiliza filter(), lista por compresión y se retorna un generador. |
| <center>*butacas_por_funcion*</center> | <center> ✅ </center> | Se utliza filter() y listas por compresión. |
| <center>*salas_de_pelicula*</center> | <center> ✅ </center> | Se utiliza filter(), lista por compresión y se retorna un generador.|

## ✅ Utiliza 3 o más generadores
| Función implementada | Confirmación | Detalles función |
|:---------:|:---------:|:---------:|
| <center>*nombres_butacas_altas*</center> | <center> ✅ </center> |Se utiliza filter(), listas por compresión, map() y se retorna un srt generado por compresión. |
| <center>*nombres_persona_genero_mayores*</center> | <center> ✅ </center> | Se utiliza filter, listas por compresión, map() y se retorna un set generado por compresión. |
| <center>*genero_comun*</center> | <center> ✅ </center> | Se utiliza filter, listas por compresión, map() y la función ```Counter``` del módulo ```collections``` y finalmente un reduce() de ```functools``` para retornar un string según corresponda. |
| <center>*edad_promedio*</center> | <center> ✅ </center> | Se utiliza filter, listas por compresión, map(). Se utiliza sum para sumar todas las edades y la función  ```ceil``` del módulo ```math``` que realiza aproximación por techo. Luego se retorna el string correspondiente.|
| <center>*obtener_horarios_disponibles*</center> | <center> ✅ </center> | Se utiliza filter, listas por compresión, reduce() de ```functools``` y la función ```Counter``` del módulo ```collections``` y luego se retorna un set por compresión.|
| <center>*personas_no_asisten*</center> | <center> ✅ </center> |  Se utiliza listas generadas por compresión, se crea un diccionario por compresión con key los id de las personas y values, listas generadas por compresión con id de funciones reservadas  luego se retorna un generador obtenido de un filter()|
#  API
## ✅ Obtener información
| Método implementado | Confirmación | Detalles método |
|:---------:|:---------:|:---------:|
| <center>*saludar*</center> | <center> ✅ </center> | Se realiza una request del tipo ```get```, se obtiene la respuesta de la api en un diccionario y se retorna un diccionario con el ```status_code``` y el ```saludo```.|
| <center>*verificar_informacion*</center> | <center> ✅ </center> | Se realiza una request del tipo ```get```, se obtiene la respuesta de la API en un diccionario y dependiendo si esta la pelicula en la lista enviada por la API se retorna ```True``` o ```False``` |
| <center>*dar_informacion*</center> | <center> ✅ </center> | Se realiza una request del tipo ```get```, entregando en ```params``` un diccionario con la pelicula dada, se obtiene la respuesta de la API en un diccionario y se retorna un diccionario con el ```status_code``` y el ```mensaje```|
| <center>*dar_informacion_aleatoria*</center> | <center> ✅ </center> |  Se realiza una request del tipo ```get``` y se obtiene la respuesta de la API en un diccionario, donde dependiendo del status_code se realiza otra request del tipo  ```get```  con el enlace enviado por parte de la API, y se retorna un diccionario con el status code de la segunda request y el mensaje de la API, o se retorna el status code la primera request y el primer mensaje de la API.|

## ✅ Modificar información
| Función implementada | Confirmación | Detalles función |
|:---------:|:---------:|:---------:|
| <center>*agregar_informacion*</center> | <center> ✅ </center> | Se realiza una request del tipo ```post```, entregando como header un diccionario de la forma ```{"Authorization": access_token, }```" y un diccionario como data, se obtiene la respuesta de la API en un diccionario y según el ```status_code``` se retorna un string o el mensaje de la API.|
| <center>*actualizar_informacion*</center> | <center> ✅ </center> |  Se realiza una request del tipo ```patch```, entregando como header un diccionario de la forma ```{"Authorization": access_token, }```" y un diccionario como data, se obtiene la respuesta de la API en un diccionario y según el ```status_code``` se retorna un string o el mensaje de la API. |
| <center>*eliminar_pelicula*</center> | <center> ✅ </center> | e realiza una request del tipo ```delete```, entregando como header un diccionario de la forma ```{"Authorization": access_token, }```" y un diccionario como data, se obtiene la respuesta de la API en un diccionario y según el ```status_code``` se retorna un string o el mensaje de la API. |

## Ejecución :computer:
Los archivos modificados con las funciones pedidas son:
1. ```consultas.py``` en ```T3```
2. ```peli.py``` en ```T3```



## Librerías :books:
### Librerías externas utilizadas
La lista de librerías externas que utilicé fue la siguiente:

1. ```collections```: ```Counter()```
2. ```datetime```: ```modulo datetime``` ```strptime()```
3. ```functools```: ```reduce()```
4. ```math```: ```ceil()```
5. ```typing```: ```Generator```
6. ```request```: ```get```, ```post```,```patch```,```delete```


### Librerías propias
Por otro lado, los módulos que fueron creados fueron los siguientes:

1. ```funciones.py```: Contiene a las funciones```comparacion_titulo_mas_largo()```, ```cambiar_fecha()```,```comparacion_mayor_rating()```,```buscar_genero()```,```comparar_repeticion()```,```comparacion_rating()```,```convertir_a_datetime()```,```fecha_entre_fechas()```


## Supuestos y consideraciones adicionales :thinking:
Los supuestos que realicé durante la tarea son los siguientes:

1. Según consulte en la issue #482 se puede utilizar una tupla retorna en un reduce(), dicha tupla creada a partir de un diccionario.items()

-------



## Referencias de código externo :book:

Para realizar mi tarea saqué código de:
1. Mi desarrollo de actividad 5 para la parte de la API.

## Descuentos
La guía de descuentos se encuentra [link](https://github.com/IIC2233/Syllabus/blob/main/Tareas/Bases%20Generales%20de%20Tareas%20-%20IIC2233.pdf).