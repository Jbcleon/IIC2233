from abc import ABC, abstractmethod
from statistics import mean


class Hamburgueseria(ABC):

    def __init__(self, clientes, stock):
        self.stock = stock
        self.clientes = clientes

    @abstractmethod
    def promedio_evaluaciones(self):
        pass

    @abstractmethod
    def restar_stock(self):
        self.stock -= 1

    @abstractmethod
    def numero_clientes(self):
        return len(self.clientes)


class HamburgueseriaVegana(Hamburgueseria):
    # recuerda que deben heredar

    def __init__(self, clientes, stock, evaluaciones_veggie):
        super().__init__(clientes, stock)
        self.evaluaciones_veggie = evaluaciones_veggie

    def promedio_evaluaciones(self):
        return mean(self.evaluaciones_veggie)

    def restar_stock(self):
        super().restar_stock()

    def numero_clientes(self):
        super().numero_clientes()


class HamburgueseriaCarnivora(Hamburgueseria):
    # recuerda que deben heredar
    def __init__(self, clientes, stock, evaluaciones_carnivora):
        super().__init__(clientes, stock)
        self.evaluaciones_carnivora = evaluaciones_carnivora

    def promedio_evaluaciones(self):
        return mean(self.evaluaciones_carnivora)

    def restar_stock(self):
        super().restar_stock()

    def numero_clientes(self):
        super().numero_clientes()
