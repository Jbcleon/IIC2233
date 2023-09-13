import threading
import time


def deletrea_palabra(palabra, periodo):
    for caracter in palabra:
        time.sleep(periodo)
        print(threading.current_thread().name, caracter.upper())


# Instancia 3 threads distintos y ejecútalos con los parametros dados.
a = threading.Thread(
    name='Palabra a', target=deletrea_palabra, args=('ola', 5))
b = threading.Thread(name='Palabra b', target=deletrea_palabra, kwargs={
                     'palabra': 'Chao', 'periodo': 1})
a.start()
b.start()
