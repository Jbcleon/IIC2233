# Tarea 2: DCConejoChico 🐇💨

## Consideraciones generales :octocat:



### Cosas implementadas y no implementadas :white_check_mark: :x:

#### Entrega Final: 46 pts (75%)
# Ventanas  
| Item implementado | Confirmacion | Detalles item |
|:---------:|:---------:|:---------:|
| <center>*Ventana Inicio*</center> | <center> ✅ </center> | La implementación de la Ventana Inicio está en el archivo con la siguiente ruta  ```cliente/frontend/ventana_inicio.py```, en este archivo existe 3 clases, clase ```VentanaInicio``` , clase ```InputQLineEdit```, clase ```VentanaReglas```. En ```VentanaInicio``` es en donde se instancia todo lo solicitado, el ```logo DCConejoChico``` *linea 75*, una ```QLineEdit``` en la cual se instancia la clase ```InputQLineEdit``` de la ```*linea 222``` donde se reescribió su método mousePressEvent. También se instancia un ```boton Ingresar``` *linea 108*, un ```boton Reglas``` *linea 123 y un ```botón Salir``` *linea 139*. El botón reglas se conecta a un método llamado ```ventana_reglas``` *linea 211* en el cual se instancia la clase ```VentanaReglas``` la cual hereda de QDialog *linea 235*. También se instancia un QGroupBox para salón fama que contiene QLabels, estas labels  crean en el método ```crear_labels_usuarios``` el cual retorna una lista de labels. Esta clase ```VentanaInicio``` posee ```senal_validacion_usuario``` la cual se conecta en la clase ```Cliente``` del archivo con ruta ```cliente/cliente.py``` en el método ```instanciar_ventana_inicio```.  |
| <center>*Ventana Juego*</center> | <center> ✅ </center> | La implementación de la Ventana Juego está en el archivo con la siguiente ruta ```cliente/frontend/ventana_juego.py```. En este archivo se define la clase ```VentanaJuego``` la cual hereda de ```QMainWindow```, en esta clase se instancia todo lo solicitado en el enunciado,es decir, las tres secciones con el tiempo,las vidas, los botones de pausa y salir, el inventario y el laberinto. Esto lo construí mediante tres clases: <br><br> La primera clase llamada ```Menu``` la cual hereda de QWidget, y se encuentra en el archivo con ruta ```cliente/frontend/frontend_menu.py```, en el cual se crea la clase mencionada, y en esta se instancia ```QLabel Tiempo``` *linea 64*, ```QLabel Vidas``` *linea 73*, ```Boton Salir``` *linea 82*, ```Boton pausa``` *linea 97*, ```QGroupBox inventario``` *linea 112*, ```QGridLayout para items inventario``` *linea 121*, ```QLabel titulo inventario``` *linea 164*. Algo fundamental es que dentro de este archivo se crea una clase ```ItemClickeable```  *linea 192*,que hereda de QLabel y es usado para definir las label de los posibles items en la grilla correspondiente y puedan ser utilizados, ya que se reescribe su método mousePressEvent. La clase ```Menu``` posee senales ```senal_pausar_juego``` y ```senal_usar_item```, las cuales también se conectan en la clase Cliente mencionada en el método ```crear_juego```. <br><br>La segunda clase llamada ```Laberinto``` que hereda de QWidget y se encuentra en el archivo con ruta ```cliente/frontend/frontend_laberinto.py```, en esta clase se implementa todo lo necesario para que el laberinto del juego sea visualmente correcto. Es decir se implementa una ```QGridLayout``` de labels para cada elemento del tablero ya sea "Fondo" o "Pared" , estas labels son de la clase ```CeldaClickeable``` que hera de QLabel y reescribe su método mousePressEvent. Es la clase ```Laberinto``` se implementan diferentes métodos fundamentales, por ejemplo, ```aparecer_personajes``` *linea 87*,  método que al que esta conectada una senal que proviene del backend, al igual que el método ```mover_elemento``` *linea 136*. Esta clase posee dos senales ```senal_avisar_click``` y ```senal_click_invalido``` fundamentales para el uso de items durante el juego mediante clicks y son conectadas también en la clase ```Cliente``` mencionada, en el método ```crear_juego``` <br><br> La tercera clase llamada ```Final``` que hereda de QWidget y se encuentra en el archivo con ruta ```cliente/frontend/frontend_final.py``` en esta se instancia una ```QLabel logo```,```QLabel Titulo```,  ```QLabel puntaje usuario```, ```QPushButton Salir```. <br><br> Estas 3 clases son instanciadas en la ```VentanaJuego```, y un aspecto importante es el uso de QStackedWidget el cual referencio en la sección correspondiente, este me permite mostrar el final dentro de la misma ventana, y algunos de los métodos fundamentales que posee esta clase son ```mostrar_final``` linea 152, encargado de cambiar el indice del StackedWidget permitiendo mostrar final tal como su nombre, métodos  ```parar_sonido``` o ```empezar_sonido``` ya sea de victoria o derrota, desde linea 132 a 150. Y uno de los métodos principales es ```keyPressEvent```, el cual detecta si se presionó las teclas ```W,A,S,D``` para movimiento ConejoChico, la tecla ```P``` para pausar el juego y la tecla ```G``` para recoger un item, cada una de estas emite una senal según corresponda. Por lo tanto las senales que posee clase ```VentanaJuego``` son ```senal_mover_conejo```,```senal_cheatcode_eliminar_villanos```,```senal_cheatcode_tiempo_vidas```,```senal_recoger_item```, todas estas senales también son conectadas también en la clase ```Cliente``` mencionada, en el método ```crear_juego``` |


# Personajes o elementos de DCConejoChico
| Item implementado | Confirmacion | Detalles item |
|:---------:|:---------:|:---------:|
| <center>*ConejoChico*</center> | <center> ✅ </center> | El Frontend de ConejoChico se encuentra en el archivo con ruta ```cliente/frontend/frontend_personajes.py``` aquí se crea una clase que herada de QLabel y posee difentes métodos enficados principalmente en la animación y movimiento de ConejoChico, un aspecto importante a considerar es el uso de QPropertyAnimation del módulo PyQt6.QtCore, la idea la referencio en la sección correspondiente. El backend de ConejoChico se encuentra en el archuvo con ruta ```cliente/backend/backend_conejochico.py``` donde se implementa toda la lógica detras de este personaje, ya sea su movimiento a través del tablero *linea 83*, las colisones *linea 115*, entre otros.|
| <center>*Lobos*</center> | <center> ✅ </center> |El Frontend de Lobos se encuentra en el archivo con ruta ```cliente/frontend/frontend_personajes.py``` Ya sea LoboVertical o LoboHorizontal y ambas heredan de QLabel, casa clase posee métodos enfocados principalmnente en el movimiento y animación de Lobos, al igual que conejo la animación Se realiza mediante QPropertyAnimation y un QTimer que va cambiando de sprites para simular el movimiento. El backen de lobos se encuentra en el archivo con ruta ```cliente/backend/backend_lobos.py``` Donde se implementa la lógica de movimiento de lobos según su dirección, las colisiones con ConejoChico y maneja el hecho de alcanzar una explosion de bombas que hayan sido colocadas, entre otros..|
| <center>*Cañon de Zanahoria*</center> | <center> ✅ </center> | Para la implementación de cañones de zanahoria, me enfoque realmente en las Zanahorias y su movimiento, los canones tienen su frontend en el archivo de ruta ```cliente/frontend/frontend_elementos.py``` donde se setea su sprite segpun tipo,  y su backend en el archivo de ruta ```cliente/backend/backend_elementos.py```, más que nada se usan de posicionamiento, lo importante es el frontend zanahoria ubicado en el mismo archivo de cañones y el backend se zanahoria ubicado en el archivo de ruta ```cliente/backend/backend_zanahoria.py``` donde se implementa toda la lógica de las zanahorias, y colisión con ConejoChico. |
| <center>*Bomba Manzana*</center> | <center> ✅ </center> |La implementación de bomba manzana posee en primera instancia frontend en el archivo de ruta ```cliente/frontend/frontend_elementos.py``` donde se utiliza la clase ```Bomba``` que setea el sprite correspondiente y se muestra en el tablero, luego de ser recogida por ConejoChico se guarda en inventario seteando una sprite de 100x100, y la parte de explosión posee clase ```Explosión``` en el mismo archivo. Tambien posee backend para posicionamiento en el archivo de ruta ```cliente/backend/backend_elementos.py```, pero la lógica principalmente de la implementación de la explosión se lleva a cabo en el archivo de ruta ```cliente/backend/backend.py``` a través de los métodos ```usar_item``` y ```posicionar_bomba```.|
| <center>*Bomba Congeladora*</center> | <center> ✅ </center> | La implementación de bomba congeladora posee en primera instancia frontend en el archivo de ruta ```cliente/frontend/frontend_elementos.py``` donde se utiliza la clase ```Bomba``` que setea el sprite correspondiente y se muestra en el tablero, luego de ser recogida por ConejoChico se guarda en inventario seteando una sprite de 100x100, y la parte de explosión posee clase ```Explosión``` en el mismo archivo. Tambien posee backend para posicionamiento en el archivo de ruta ```cliente/backend/backend_elementos.py```, pero la lógica principalmente de la implementación de la explosión se lleva a cabo en el archivo de ruta ```cliente/backend/backend.py``` a través de los métodos ```usar_item``` y ```posicionar_bomba```.|



# Fin Nivel o Juego
| Item implementado | Confirmacion | Detalles item |
|:---------:|:---------:|:---------:|
| <center>*Fin del nivel*</center> | <center> ✅ </center> | La implementación de final nivel se encuentra en varios archivos, la lógica se encuentra en el archivo de ruta ```cliente/backend/backend.py``` a través del método ```pasar_nivel``` donde se reinicia todo y se cambia al tablero correcto, se suma el puntaje de nivel al puntaje acumulado, entre otros, en este método al sumar una al self.nivel de igual manera se involucra con el Fin de juego debido a la al setter de la property ```nivel```. Un aspecto importante es que al perder una vida ConejoChico se llama al método ```reiniciar_nivel``` si es que posee vidas disponibles si no también debido al setter de la property ```vidas``` se llama al método ```terminar_nivel```. |
| <center>*Fin del Juego*</center> | <center> ✅ </center> | Al finalizar el juego ya sea con una ```Derrota``` o ```Victoria``` dependiendo de los setter de ```vidas```, ```tiempo_nivel```,```nivel``` se llama al método ```terminar_juego``` en el cual se emite senal para reproducir un audio según el estado correspondiente, y la senal de mostrar el ```Final``` dentro de la ```VentanaJuego```.|

# Cheatcodes-Pausar-Recoger
| Item implementado | Confirmacion | Detalles item |
|:---------:|:---------:|:---------:|
| <center>*Pausar (P)*</center> | <center> ✅ </center> | Para pausar el juego existen dos posibilidades, mediante el botón Pausa de la clase ```Menu``` de ```VentanaJugo``` o a traves del ```keyPressEvent``` definido dentro de la clase ```VentanaJuego```, en ambos casos se conecta una senal con el método ```pausar_juego``` dentro de la clase ```Juego``` del archivo con ruta ```cliente/backend/backend.py```.|
| <center>*Recoger (G)*</center> | <center> ✅ </center> |Para recoger un item se debe presionar la letra G obviamente se manda una senal a backend, archivo ubicado en la ruta ```cliente/backend/backend.py``` mediante el método ```recoger_item``` de la clase ```Juego``` se revisa si existe una bombe donde esta posicionado ConejoChico y si es así se recoge y se manda una senal para que sea guardada en el inventario en el frontend. |
| <center>*Cheatcodes ( K+I+L, I+N+F)*</center> | <center> ✅ </center> |Los Cheatcodes son creados en el archivo de ruta ```cliente/frontend/ventana_juego.py``` se crean en el método ```definir_cheatcodes``` *linea 82* de la clase ```VentanaJuego``` y se utiliza QShortcut, el usop esta referenciado en la sección corresponidente. Se conectan a métodos ```avisar_cheatcode_enemigos``` o ```avisar_cheatcode_tiempo_vida``` segpun corresponda donde se emite una senal que en la clase ```CLiente``` ya mencionada se conecta con el método ```activar_cheatcode_enemigos``` o ```activar_cheatcode_vidas_tiempo``` según corresponda, estos métodos estan dentro de la clase ```Juego``` en el archivo de ruta ```cliente/backend/backend.py```, donde se ejecuta la lógica correspondiente. |

# Networking
| Item implementado | Confirmacion | Detalles item |
|:---------:|:---------:|:---------:|
| <center>*Cliente*</center> | <center> ✅ </center> | La lógica de cliente está implementada en el archivo con ruta ```cliente/cliente.py``` Aquí se instancia ```VentanaInicio```,```VentanaJuego```, mediante el método ```crear_juego``` de la clase ```Cliente``` se instancia y se conectan todas las senales para que el juego funcione correctamente, se válida el formato de input de usuario y se consulta al servidor si no está en la lista de bloqueados, se procesa las respuestas desde el servidor según la ```operación```, se utiliza una clase ```Mensaje``` para enviar y recibir información, se actualiza el salón de la fama antes de mostrar ```VentanaInicio```, entre otras acciones. |
| <center>*Servidor*</center> | <center> ✅ </center> | La lógica de servidor se implementa en el archivo de ruta ```servidor/servidor.py```, mediante la clase ```Servidor```,en este se implementa todo lo necesario para recibir información, procesarla y enviar respuestas, a cada cliente se le asigna un thread encargado de escuchar los mensajes desde ```Cliente```, y se implementa un thread encargado de aceptar conexiones de posibles clientes. Tambien se envian mensajes de clase ```Mensaje```.|


# Funciones comunicación cliente-servidor
| Item implementado | Confirmacion | Detalles item |
|:---------:|:---------:|:---------:|
| <center>*Decodificación*</center> | <center> ✅ </center> |La función  ```decodificar_mensaje``` esta implementada tanto en el archivo de ruta ```servidor/funciones_servidor.py``` y el archivo de ruta```cliente/funciones_cliente.py```. En esta función se retorna un bytearray, luego de realizar el proceso inverso que la función ```codificar_mensaje```, es decir, se juntan todos los bloques de 36 bytes y no se agregan los 0 en caso de existir, debido a que se agrega solo el resto. |
| <center>*Desencriptación*</center> | <center> ✅ </center> | La función ```desencriptar_mensaje``` esta implementada tanto en el archivo de ruta ```servidor/funciones_servidor.py``` y el archivo de ruta ```cliente/funciones_cliente.py```. En esta función se retorna un bytearray con el mensaje desencriptado, el método es bien particular se toma en cuenta el número n al inicio y el largo del mensaje decodificado, y sabemos que la repartición de cada elemento en A o B o C dependerá del resto del mensaje al ser dividido en 3. Y luego de eso se junta el mensaje con la función creada ```juntar_mensaje```.|




# Archivos
|  Archivos | Confirmacion | Objetivo |
|:---------:|:---------:|:---------:|
| <center>*Sprites*</center> | <center> ✅ </center> | Se utiliza cada sprite dada, mediante QPixmap agregados a QLabel, creo que no me falto ninguna, utilicé el sprite ```manzana_burbuja.png``` para la bomba en el laberinto y ```manzana.png``` para la bomba en el inventario, y lo mismo para la bomba congeladora.   |
| <center>*Sonidos*</center> | <center> ✅ </center> |Se utiliza ```victoria.wav``` y ```derrota.wav```  |
| <center>*Laberintos*</center> | <center> ✅ </center> |Selee cada archivo de laberinto  ```.txt``` y se almacena como una lista de lista como una constante de ```parametros.py``` |
| <center>*parametros.py*</center> | <center> ✅ </center> |Se utilizan los parametros dados y agregué nuevos, no se si es correctos pero dentro de este archivo importe cierta funciones por ejemplo para crear un color que alfinal sería una CONSTANTE, o la función que lee los tableros. Le cambie la posición a este archivo para que esté dentro de la carpeta ```cliente``` debido que lo uso solo en frontend y backend. |


# Funciones entrega intermedia
| Funciones | Confirmacion | Objetivo |
|:---------:|:---------:|:---------:|
| <center>*validacion_formato*</center> | <center> ✅ </center> | Utilizo esta función en el archivo con ruta ```cliente/cliente.py |
| <center>*usuario_permitido*</center> | <center> ✅ </center> | Está implementada, pero no la utilicé debido a que era un poco innecesario ya que en el archivo de ruta ```servidor/servidor.py``` solo utilicé la condición ```if usuario in self.usuarios_bloqueados:```|
| <center>*riesgo_mortal*</center> | <center> ✅ </center> |Está implementada pero tampoco la utilicé debido a que en el backen de conejo tengo un método llamado ```validar_movimiento``` que revisa las colisiones, debido a que ConejoChico solamente avanza através del laberinto. |
| <center>*usar_item*</center> | <center> ✅ </center> |Esta función está implementada, pero tampoco |
| <center>*calcular_puntaje*</center> | <center> ✅ </center> |Esta función la implemento en el archivo de ruta ```cliente/backend/backend.py``` en la ```linea 258```|
| <center>*validar_direccion*</center> | <center> ✅ </center> | Esta función la utilizo en el archivo de ruta ```cliente/backend/backend_conejochico.py``` en la ```linea 88``` |
| <center>*serializar_mensaje*</center> | <center> ✅ </center> |Esta función no la utilizo debido a que serializaba ```str``` pero mis mensajes son un objeto de la clase ```Mensaje``` y utilizo ```pickle``` |
### Y las demas funciones claramente las uso para el envio de mensajes cliente-servidor




## Ejecución :computer:
Los módulos principales de la tarea son el archivo ```main.py``` en la carpeta ```servidor``` con la siguiente ruta ```servidor/main.py```, y el archivo ```main.py``` en la carpeta ```cliente``` con la siguiente ruta ```cliente/main.py```. Se debe tener en cuenta que se ejecita primero el archivo ```main.py``` de la carpeta servidor para que los clientes se puedan conectar, si no no será posible la conexión. A parte cree los siguientes archivos:
# Carpeta ```Cliente```
1. ```cliente.py```
2. ```funciones_cliente.py```
3. ```mensaje.py```
4. ```parametros_cliente.json```
5. ```thread_escuchar.py```
### Carpeta backend
1. ```backend_conejochico.py```
2. ```backend_elementos.py```
3.  ```backend_lobos.py```
4. ```backend_zanahorias.py```
5. ```backend.py```
6. ```funciones_backend.py```
7. ```instanciar_elementos.py```

### Carpeta frontend
1. ```frontend_elementos.py```
2. ```frontend_final.py```
3. ```frontend_laberinto.py```
4. ```frontend_menu.py```
5. ```frontend_personajes.py```
6. ```ventana_inicio.py```
7. ```ventana_juego.py```

# Carpeta ```Servidor```
1. ```servidor.py```
2. ```funciones_servidor.py```
3. ```mensaje.py```
4. ```parametros_servidor.json```
5. ```puntaje.txt```

### Una consideración importante es que ubiqué la carpeta ```assets``` dentro de la carpeta ```cliente```

## Librerías :books:
### Librerías externas utilizadas
La lista de librerías externas que utilicé fue la siguiente:

1. ```PyQt6```: ```En la mayoría de archivos de la carpeta cliente, y en referencias expongo los modulos y funciones utilizadas en las que saqué algunas ideas```

2. ```copy```: ```deepcopy()```  Utilizado en ```backend.py```, ```funciones_backend.py```
3. ```os```: ```path/ join()```Utilizado en ```frontend_elementos.py```,```frontend_final.py```,```frontend_laberinto.py```,```frontend_menu.py```,```frontend_personajes.py```,```ventana_inicio.py```,```ventana_juego.py```,```main.py```
4. ```pickle```: ```loads()```,```dumps()```
5. ```socket```: ```socket()```,```AF_INET, SOCK_STREAM```
6. ```json```: ```load()```
7. ```sys```:```__excepthook__```, ```argv```, ```exit```
8. ```threading```: ```Thread()```,```Lock()```

### Librerías propias
Por otro lado, los módulos que fueron creados fueron los siguientes:

1. ```backend.funciones_backend```: Contiene a todas las funciones creadas en la entrega intermedia, y otras que surgieron a partir de esas mismas es decir son un tipo "variante".
2. ```backend.instanciar_elementos```:  Posee la función ```instanciar_elementos``` la cual realiza lo que dice su nombre y retorna instancias QObjects de elementos según corresponda.
3. ```backend.backend_conejochico```: Contiene la clase ```ConejoChico``` encargada de la lógica detras de Conejochico, un QObject
4. ```backend.backend_elementos```: Contiene las clases```Canon, BombaManzana, BombaCongelacion`,Explosión``son QObject
5. ```backend.backend_zanahorias```: Contiene las clases ```ZanahoriaHorizontal``` y ```ZanahoriaVertical``` Son QObject
6. ```backend.backend_lobos```: Contiene las clases ```LoboVertical``` y ```LoboHorizontal```Son QObject
7. ```frontend.frontend_personajes```: Contiene las clases ```ConejoChico```, ```LoboHorizontal```,```LoboVertical``` Son QLabel
9. ```frontend.frontend_elementos```: Contiene las clases ```Canon```,```Bomba```,```Zanahoria```,```Explosion``` son QLabel
10. ```frontend.frontend_menu```: Contiene la clase ```Menu``` que hereda de QWidget y la clase ```ItemClickeable``` heredade  QLabel
11. ```frontend.frontend_laberinto```: Contiene la clase ```Laberinto``` que hereda de QWidget y la clase ```CeldaClickeable``` que hereda de QLabel
12. ```frontend.frontend_final```: Contiene la clase ```Final``` que hereda de QWidget
13. ```mensaje```: Contiene la clase ```Mensaje``` Esta está tanto en carpeta cliente como carpeta servidor
14. ```funciones_cliente```: Contiene todas las funciones para hacer un envio correcto de mensajes según lo solicitado y recibir mensajes
15. ```frontend.ventana_inicio```: Contiene las clases ```VentanaInicio``` que hereda de QWidget, la clase ```InputQLineEdit``` que hereda de QLineEdit, la clase ```VentanaReglas``` que hera de QDialog
16. ```frontend.ventana_juego```: Contiene la clase ```VentanaJuego``` que hereda de QMainWindow
17. ```backend.backend```: Contiene la clase ```Juego``` Que posee toda la lógica detrás del juego y hereda de QObject
18. ```thread_escuchar```: Contiene la clase ```ThreadEscuchar``` que hereda de QThread
19. ```cliente```: Contiene la clase ```Cliente``` que hereda de QObject
20. ```servidor```:Contiene la clase ```Servidor``` 
21 ```funciones_servidor```:Contiene todas las funciones para hacer un envio correcto de mensajes según lo solicitado y recibir mensajes


## Supuestos y consideraciones adicionales :thinking:

### Una consideración importante es que desarrollé el juego en un Macbook Air M1, no se si funcionará correctamente en otros sistemas operativos, aun que sería lo esperable : )
Los supuestos o consideraciones que realicé durante la tarea son los siguientes:

1. No es un supuesto pero algo a considerar es que tuve que borrar los comentarios de explicación de cada método del archivo ```backend.py```  debido al máximo de 400 lineas de código, de igual manera creo que todos los métodos y lo que se realiza en la lógica poseen nombres bastante descriptivos o al menos eso intenté : ( 
2. Al pausar el juego ya sea con el botón de ventana de juego o la tecla P, se paran todos los timer de movimiento y se bloquea el movimiento de ConejoChico, por lo tanto cuando se reanuda queda en la posición en la que fue pausado, puede ser una ventaja para quién este jugando el juego, no estoy al tanto si había que realizarlo de otra manera, debido a que el enunciado es bien general
3. Otra consideración a tener en cuenta es que en el enunciado no estaba especificado cada cuantos segundos debía dispararse una zanahoria (creo), por lo tanto en un principio se disparaban al chocar con la pared, pero esto hacía que los niveles fueran casi imposibles y por lo tanto le fije un tiempo de 1,5 s a los timer que disparan zanahorias.
4. Otra consideración es que ConejoChico es inmune a los efectos de bomba manza y bomba congeladora, estas solo afectan sobre los lobos.
5. Los archivos de laberintos se abren en el archivo ```parametros.py``` y se almacenan en una variable constante como una lista de listas
6. Si un usuario juega DCConejoChico y se pasa el juego su puntaje queda guardado, pero si se une al juego nuevamente con el mismo usario y pase un nivel sus datos se reinician, al obtenido en la ultima instancia.
7. En la distribución de puntajes dice ```A medida que avanza de nivel, ConejoChico aumenta su velocidad``` pero eso no esta indicado en el enunciado, solo los lobos aumentan su velocidad, por lo tanto la velocidad de ConejoChico es la misma en todos los niveles.
8. Al utilizar el CheatCode K+I+L se eliminan todos los lobos y zanahorias, pero la sprite de canon no se elimina debido a que es considerada como una pared y no afecta a ConejoChico, ya que las zanahorias son las que afectan.

9. La ventana juego tiene un tamaño fijo y no se puede Agrandar.
PD: <una última consideración (de ser necesaria) o comentario hecho anteriormente que se quiera **recalcar**>


-------





## Referencias de código externo :book:

Para realizar mi tarea saqué código de:
# En realidad mas que sacar código estoy citando en donde conseguí información sobre alguna función o de que página me surgieron ideas
1. https://python-forum.io/thread-36260.html: saqué una idea de como implementar un QDialog  , comentario de Axel_Erfurt ```VentanaReglas``` hereda de QDialog en ```linea 235``` en archivo ```ventana_inicio.py```


2. https://stackoverflow.com/questions/45623918/using-qstackedwidget-for-multi-windowed-pyqt-application: De esta página saqué la idea para poder mostrar el final en VentanaJuego, si bien usan PyQt5 funcionaba de igual manera en PyQt6 QStackedWidget 
3. \< https://forum.qt.io/topic/141424/pyqt6-creating-keyboard-shortcuts/2>: De esta foro saque la idea y probando cosas de QShortcut y un compañero me dijo que ahora pertenecían al módulo de PyQt6.QtGui y no al de PyQt6.QtWidgets como en PyQt5 

4. \<https://zetcode.com/pyqt/qpropertyanimation/>: De esta página saque información para poder lograr una animación buena para ConejoChico, Lobos y Zanahorias, utilizando el método QPropertyAnimation








## Descuentos
La guía de descuentos se encuentra [link](https://github.com/IIC2233/Syllabus/blob/main/Tareas/Bases%20Generales%20de%20Tareas%20-%20IIC2233.pdf).