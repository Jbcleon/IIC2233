from abc import ABC, abstractmethod


class Inmueble(ABC):
    def __init__(self, n, m, banios, habs, *args, **kwargs) -> None:
        self.n = n
        self.m = m
        self.banios = banios
        self.habs = habs

    @abstractmethod
    def precio(self):
        pass

    @abstractmethod
    def describir(self):
        print(f'Tipo de propiedad: {self.__name__} con Número: {self.n}')
        print(f'Posee {self.banios} baños y {self.habs} habitaciones.')
        print(f'Precio: {self.precio()}')


class Casa(Inmueble):
    def __init__(self, n, m, banios, habs, par, niv, *args, **kwargs) -> None:
        super().__init__(n, m, banios, habs, *args, **kwargs)
        self.par = par
        self.niv = niv

    def precio(self):
        precio = 1000*(self.banios*self.habs*self.niv*self.m/(10+10*self.par))
        return precio

    def describir(self):
        return super().describir()


class Depto(Inmueble):
    def __init__(self, n, m, banios, habs, elev, piso, *args, **kwargs) -> None:
        super().__init__(n, m, banios, habs, *args, **kwargs)
        self.elv = elev
        self.piso = piso

    def precio(self):
        precio = 1000*(self.banios*self.hab *
                       self.m/(20-10*self.elv)*self.piso)
        return precio

    def describir(self):
        return super().describir()
