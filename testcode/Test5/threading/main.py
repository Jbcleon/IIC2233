'''El uso de trheads se realiza mediante el modulo threading'''
import threading
import time


def contar_ovejas():
    print('Tengo sueño')
    for numero in range(1, 11):
        print(f"{numero} oveja{'s' if numero >1 else ''}")
    print('A dormir')


a = threading.Thread(target=contar_ovejas)
'''Se crea una instancia de Thread y se almacena en a, debemos notar que al crear una instancia de threads esta no se ejecuta automaticamente '''
'''Es decir no se esta ejecutando la función contar ovjeas, solo se crea un hilo que puede ejecutarla '''

'''Se puede ejecutar la instancia Threads utilizando .start()'''


a.start()

'''Debemos saber que los threads creados de esta forma son de un solo uso'''


'''Se puede crear threads utilizando los atributos args o kargs, es decir, pasar estos a la función establecido como target '''


def contar_ovejas_hasta(max_ovejas):
    thread_actual = threading.current_thread()
    print(f"{thread_actual.name} tiene sueño...")
    for numero in range(1, max_ovejas + 1):
        time.sleep(1)
        print(f"({thread_actual.name}: {numero} oveja{'s' if numero > 1 else ''})")
    print(f"{thread_actual.name} a dormir...")


# Se crean los threads usando la clase Thread, asociada a la función objetivo para
# ser ejecutada por el thread, y los atributos de la función son ingresados en
# args o kwargs

t1 = threading.Thread(name="Thread 1", target=contar_ovejas_hasta, args=(10,))
t2 = threading.Thread(
    name="Thread 2", target=contar_ovejas_hasta, kwargs={"max_ovejas": 15})
t1.start()
t2.start()
