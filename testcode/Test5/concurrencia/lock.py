import threading
import time
# El mismo lock para todos los threads
'''}Notamos que se utilizaa el mismo lock para todos los threading de un archivo'''
lock_global = threading.Lock()

'''DEMASIADO IMPORTANTE QUE EL LOCK SEA GGLOBAL'''


def sumador_con_seccion_critica(contador, lock):
    for _ in range(10):
        # Pedimos el lock antes de entrar a la sección crítica.
        lock.acquire()
        # --- Sección crítica ---.
        # Está garantizado que en estas líneas sólo habrá un thread a la vez.
        contador.valor += int(1)
        # --- Fin de la sección crítica ---.
        # Liberamos el lock luego de salir de la sección crítica.
        lock.release()


class Contador:
    def __init__(self):
        self.valor = 0


def sumador(contador, lock):
    nombre = threading.current_thread().name
    for _ in range(10):
        with lock:
            # --- Sección crítica ---.
            # Está garantizado que en estas líneas sólo habrá un thread a la vez.
            valor = contador.valor
            print(f"{nombre}: lee {valor}")
            nuevo_valor = valor + 1
            print(f"{nombre}: suma 1 => {nuevo_valor}")
            contador.valor = nuevo_valor
            print(f"{nombre}: guarda {nuevo_valor}")
            time.sleep(1)
            # --- Fin de la sección crítica ---.


contador = Contador()
t1 = threading.Thread(name="T1", target=sumador, args=(contador, lock_global))
t2 = threading.Thread(name="T2", target=sumador, args=(contador, lock_global))

t1.start()
t2.start()

t1.join()
t2.join()
