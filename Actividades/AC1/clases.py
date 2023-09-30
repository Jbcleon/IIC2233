from abc import ABC, abstractmethod
import random


class Vehiculo(ABC):
    # Se inicializa en 0 el identificador
    identificador = 0

    def __init__(self, rendimiento: int, marca: str, energia=120, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.rendimiento = rendimiento
        self.marca = marca
        self._energia = energia
        self.identificador: int = Vehiculo.identificador
        # Se utiliza Vehiculo.identificador+=1 para que cada auto tenga su identificador propio
        Vehiculo.identificador += 1

    # @abtractmethod para que todas las subclases implementen este método
    @abstractmethod
    def recorrer(self, kilometros) -> None:
        pass

    @property
    # property que retorn el valor privado de self._energia
    def autonomia(self) -> float:
        return self._energia*self.rendimiento

    @property
    def energia(self) -> int:
        return self._energia
    # property setter encargada de que self._energia nunca pueda ser menor a 0 a partir de los valores que se le entregan

    @energia.setter
    def energia(self, energia):
        self._energia = energia
        if self._energia < 0:
            self._energia = 0


class AutoBencina(Vehiculo):
    def __init__(self, bencina_favorita: int, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.bencina_favorita = bencina_favorita

    def recorrer(self, kilometros) -> str:
        # Se define la condición para que los kilometros máximos recorridos sean los que permite self.autonomia
        if self.autonomia > kilometros:
            kms_recorridos = kilometros
        else:
            kms_recorridos = self.autonomia
        L: int = int(kms_recorridos/self.rendimiento)
        # Se le resta L a self.energia y el setter de esta property se encarga
        self.energia -= L
        return f'Anduve por {kms_recorridos}Km y gasté {L}L de bencina'


class AutoElectrico(Vehiculo):
    def __init__(self, vida_util_bateria: int, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.vida_util_bateria = vida_util_bateria

    def recorrer(self, kilometros) -> str:
        # Se define la condición para que los kilometros máximos recorridos sean los que permite self.autonomia
        if self.autonomia > kilometros:
            kms_recorridos = kilometros
        else:
            kms_recorridos = self.autonomia
        K: int = int(kms_recorridos/self.rendimiento)
        self.energia -= K
        # Se le resta K a self.energia y el setter de esta property se encarga
        return f'Anduve por {kms_recorridos}Km y gasté {K}W de energía eléctrica'


class Camioneta(AutoBencina):
    def __init__(self, capacidad_maleta: int, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.capacidad_maleta = capacidad_maleta

    def recorrer(self, kilometros) -> str:
        pass


class FaitHibrido(AutoBencina, AutoElectrico):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(vida_util_bateria=5, *args, **kwargs)

    def recorrer(self, kilometros) -> str:
        # Se debe llamar a las superclases de las que herada es decir, AutoBencina y AutoElectrico para poder concatenar ambos textos retornados
        return AutoBencina.recorrer(self, kilometros/2) + AutoElectrico.recorrer(self, kilometros/2)


class Telsa(AutoElectrico):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

    def recorrer(self, kilometros) -> str:
        # Se llama a su superclase correspondiente
        return f'{super().recorrer(kilometros)} de forma inteligente'
