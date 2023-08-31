class Item():
    def __init__(self, nombre, puntos, precio) -> None:
        self.nombre: str = nombre
        self.puntos: int = puntos
        self._precio: int = precio

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, nuevo_precio):
        if nuevo_precio >= 500:
            self._precio = nuevo_precio


class Usuario():
    def __init__(self, suscripcion: bool) -> None:
        self.sub = suscripcion
        self.canasta = []
        self._puntos: int = 0

    @property
    def puntos(self):
        return self._puntos

    @puntos.setter
    def puntos(self, nuevos_puntos: int):
        self._puntos = nuevos_puntos

    def agregar_item(self, item):
        if self.sub:
            item.precio *= 0.9
        self.canasta.append(item)

    def comprar(self):
        for item in self.canasta:
            self.puntos += item.puntos
        self.canasta = []
