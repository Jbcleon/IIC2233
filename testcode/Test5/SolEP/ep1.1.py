from threading import Thread, current_thread
import time
from random import randint


def cuenta_hasta_diez():
    nombre_thread = current_thread().name
    for numero in range(1, 11):
        time.sleep(randint(1, 5))
        print(f"{nombre_thread}: {numero}...")


# Instancia 5 threads distintos y ejecútalos.
a = Thread(name='Numero 1', target=cuenta_hasta_diez)
b = Thread(name='Numero 2', target=cuenta_hasta_diez)
c = Thread(name='Numero 3', target=cuenta_hasta_diez)
d = Thread(name='Numero 4', target=cuenta_hasta_diez)
e = Thread(name='Numero 5', target=cuenta_hasta_diez)
print('Comienzan los trheads')
a.start()
b.start()
c.start()
d.start()
e.start()
print(' ')

for i in range(100):
    print(f"Thread principal: Segundo actual: {i}")
    time.sleep(1)
