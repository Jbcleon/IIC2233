class PiezaExplosiva:
    def __init__(self, alcance: int, tipo: str, posicion: list) -> None:
        self.alcance = alcance
        self.tipo = tipo
        self.posicion = posicion

    def __str__(self) -> str:
        fila, columna = self.posicion
        texto = f"Soy la pieza {self.tipo}{self.alcance}\n"
        texto += f"\tEstoy en la fila {fila} y columna {columna}\n"
        return texto

    # TODO: Completar este método
    def verificar_alcance(self, fila: int, columna: int) -> bool:
        fila_explosiva, columna_explosiva = self.posicion
        # Inicializamos la verificación en False ya que solo si se cumple será True
        verificacion = False
        # Se debe verificar según el tipo de PiezaEcplosiva, ya sea V,H,R
        if self.tipo == 'V' and columna_explosiva == columna:
            # En este if verificamos que si la PiezaExplosiva está en la misma columna que el int columna recibido, entonces es una posición  que podría ser alcanzable.
            verificacion = True

        elif self.tipo == 'H' and fila_explosiva == fila:
            # En este elif verificamos que si la Pieza Explosiva está en la misma fila que el int fila recibido, entonces es una posición que podría ser alcanzable.
            verificacion = True

        elif self.tipo == 'R':
            # Si la posición posee la misma fila o la misma columna entonces es una posición alcanzable
            if fila_explosiva == fila or columna_explosiva == columna:  # Completar en direccion diagonal
                verificacion = True
            # Verificamos en la dirección diagonal
            # Notamos que al restar la posión dada con la posicioón de la pieza_explosiva
            # El valor absoluto de la distancia en filas y columna debe ser el mismo, si no no está en la dirección diagonal
            elif abs(fila-fila_explosiva) == abs(columna-columna_explosiva):
                verificacion = True
        return verificacion


if __name__ == "__main__":
    """
    Ejemplos:

    Dado el siguiente tablero
    [
        ["--", "V2", "PP", "--", "H2"],
        ["H3", "--", "--", "PP", "R11"]
    ]

    """
    # Ejemplo 1 - Pieza R11
    pieza_1 = PiezaExplosiva(11, "R", [1, 4])
    print(str(pieza_1))

    # Ejemplo 2 - Pieza V2
    pieza_2 = PiezaExplosiva(2, "V", [0, 1])
    print(str(pieza_2))
