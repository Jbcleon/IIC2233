from collections.abc import Callable, Iterable, Mapping
import threading
import time
from typing import Any

'''Se puede crear clases que hereden de threading.Thread y se debe reescribir su método run() para definir las instrucciones que serán ejecutadas.'''


class CuentaOvejas(threading.Thread):
    '''Hereda de threading.Thread'''

    def __init__(self, nombre, max_obejas, *args, **kwargs) -> None:
        super().__init__(name=nombre, *args, **kwargs)
        self.max_ovejas = max_obejas

    def run(self):
        # Este método define las instrucciones a ejecutar de este thread cuando se ejecuta star()
        print(f'{self.name} tiene sueño...')
        tiempo_partida = time.time()
        for numero in range(1, self.max_ovejas+1):
            time.sleep(1)
            print(f"({self.name}: {numero} oveja{'s' if numero>1 else '' })")
        print(f"{self.name} a dormir...")
        print(f"{self.name} se durmió después de {time.time() - tiempo_partida} seg.")


class CuentaLiebres(threading.Thread):  # Hereda de Thread
    """
    Este será un nuevo Cuenta Liebres basado en Thread
    Las liebres son más rápidas, así que cuenta dos por segundo
    """

    def __init__(self, nombre, max_liebres):
        super().__init__(name=nombre)
        self.max_liebres = max_liebres

    def run(self):
        print(f"{self.name} tiene sueño...")
        tiempo_partida = time.time()
        for numero in range(1, self.max_liebres + 1):
            if numero % 2 == 1:
                time.sleep(1)
            print(f"({self.name}: {numero} liebre{'s' if numero > 1 else ''})")
        print(f"{self.name} a dormir...")
        print(f"{self.name} se durmió después de {time.time() - tiempo_partida} seg.")


'''Se debe utilizar join() para esperar que todos los thread en el programa terminen correctamente'''


# Usamos la definicion de los Thread declarados en el ejemplo anterior
# Se crean los threads usando la clase Thread.
hernan = CuentaOvejas("Hernán", 5)
daniela = CuentaOvejas("Daniela", 7)
fran = CuentaLiebres("Fran", 5)
joaquin = CuentaLiebres("Joaquín", 6)
paqui = CuentaLiebres("Paqui", 20)

# Se inicializan los threads creados
hernan.start()
daniela.start()
fran.start()
joaquin.start()
paqui.start()
print("Ayudantes: Los profes se fueron a dormir...")

# Aquí incorporamos el método join() para bloquear el programa principal
daniela.join()  # No especificamos timeout, esperará lo que sea necesario
print("Ayudantes: ¡DANIELA SE DURMIÓ!")
hernan.join()  # No especificamos timeout, esperará lo que sea necesario
print("Ayudantes: ¡HERNÁN SE DURMIÓ!")
fran.join()  # No especificamos timeout, esperará lo que sea necesario
print("Ayudantes: ¡FRAN SE DURMIÓ!")
joaquin.join()  # No especificamos timeout, esperará lo que sea necesario
print("Ayudantes: ¡JOAQUÍN SE DURMIÓ!")
# Esperaremos máximo 1 segundo después del último dormido, ya es muy tarde
paqui.join(1)
print("Ayudantes: ¡(casi todos) los profes se durmieron! ¡A festejar!")

# En este punto, el programa ha esperado por los cuatro threads que creamos
# Estas líneas serán ejecutadas después de que los threads hayan terminado
for _ in range(6):
    print("Ayudantes: 🎵🎶🎵🎶🎵🎶🎵🎶🎵🎶🎵🎶🎵🎶🎵🎶")
    time.sleep(1)
print("Ayudantes: Ojalá no nos hayan escuchado...")

'''Notamos que luego de daniela.join() no se ejecuta lo que sigue de código ya que espera que el llamado start() de ese thread termine.'''
