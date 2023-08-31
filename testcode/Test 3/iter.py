''' Un iterable siempre debe que tener implementado un método __iter__ y debe retornar un objeto iterador
    Un objeto iterador siempre debe tener un método __next__ es decir next(iterador) y esto retornará un valor.

'''


class Iterable:
    def __init__(self, objeto) -> None:
        self.objero = objeto

    def __iter__(self):
        return Iterador(self.tablero)


class Iterador:
    def __init__(self, iterable) -> None:
        # Se realiza una copia del iterable para no afectar los valores originales
        self.iterable = iterable.copy()

    # Se define el método __iter__ ya que si no lo implementamos para el for esta clase no será iterable
    def __iter__(self):
        return self

    # Se define el método next
    def __next__(self):
        if not self.iterable:
            raise StopIteration("Llegamos al final")
        else:
            valor = self.iterable.pop(0)
            return valor


''''
    Podemos definir iteradores personalizados que recorran los datos de una cierta forma
'''
# ejemplo


class IteradorSort:
    def __init__(self, iterable) -> None:
        self.iterable = iterable.copy()

    # Se define el método __iter__
    def __iter__(self):
        # Se ordena con sort() el iterable antes de comenzar a recorrerlo
        self.iterable.sort()
        return self

    def __next__(self):
        if not self.iterable:
            raise StopIteration('Llegamos al final')
        else:
            valor = self.iterable.pop(0)
            return valor


datos = [5, 1, 3, 2, 4]
iterable = IteradorSort(datos)
for i in iter(iterable):
    print(i, end=" ")


################################################################################################################
'''
    Generadores
    
    Los generadores son un caso especial de los iteradores. Los generadores nos permiten iterar sobre secuencias
    de datos sin la necesidad de almacenarlos en alguna estructura especial, evitando el uso innecesario de memoria.
    
    Se crean utlizando parentesis
'''
# ejmplo
print(' ')
generador = (i for i in range(6))

# Solo se puede iterar una vez
for i in generador:
    print(i)

# Es decir, en este no se mostrará nada
for i in generador:
    print(i)

# Por lo que se debe crear uno nuevo

'''
    Concluimos que una ventaja de los generadores es que consumen mucho menos memoria, ya que generan cada nuevo elemento
    de la secuencia cuando se le solicita, y no mantienen todos los elementos de la secuencia en memoria. 
'''

################################################################################################################

'''
    Funciones generadoras
    
    Las funciones en Python también tienen la posibilidad de funcionar como generadores, con la sentencia yield. El statement yield 
    es un análogo a return, con ciertas diferencias. Por un lado, yield se encarga de retornar el valor indicado, pero también se asegura
    que en la próxima llamada a la función, la ejecución parta desde donde se dejó antes.
'''

print('')


def conteo_decreciente(n):
    print(f"Contando en forma decreciente desde {n}")
    while n > 0:
        yield n
        n -= 1


x = conteo_decreciente(10)
for number in x:
    print(number)


'''
    El método send() permite enviar un valor hacia el generador, lo que significa que la expresión yield lo recibirá. 
    El valor enviado puede ser usado para asignarlo a otra variable, por ejemplo v = yield value guardará en la variable v el valor enviado con send().
'''


def funcion_generadora_send():
    contador = 0
    while True:
        valor_recibido = yield contador
        print("Hemos recibido {}".format(valor_recibido))
        if valor_recibido is None:  # Consideraremos 0 si nos llega un None
            valor_recibido = 0
        print("Sumaremos {} a nuestro contador".format(valor_recibido))
        contador += valor_recibido  # Sumamos el valor recibido al contador que llevamos


generador_send = funcion_generadora_send()
next(generador_send)
# a hecho el primer yield, podemos enviarle valores a la función generadora:

generador_send.send(5)
