class Mensaje:
    def __init__(self, operacion=None, informacion=None, estado=None) -> None:
        self.operacion = operacion
        self.informacion = informacion
        self.estado = estado
