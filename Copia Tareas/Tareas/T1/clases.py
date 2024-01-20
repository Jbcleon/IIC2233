from abc import ABC, abstractmethod


class ContarDiagonal(ABC):
    def __init__(self, fila: int, columna: int, columnas_totales: int, filas_totales: int,
                 condicion: bool = True, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.fila = fila
        self.columna = columna
        self.columnas_totales = columnas_totales
        self.filas_totales = filas_totales
        self.condicion = condicion
        # Se define por defecto el atributo privado diagonales en 0
        self._diagonales = 0

    @property
    # property encargada de retornar el valor del atributo privado diagonales
    def diagonales(self):
        return self._diagonales

    @diagonales.setter
    def diagonales(self, diagonal):
        # setter encargado de modificar el valor del atributo privado diagonales
        self._diagonales = diagonal
        if self._diagonales < 0:
            self._diagonales = 0

    @abstractmethod
    # Método abtracto que totas las subclases deben implementar
    def diagonales_totales(self):
        pass


class ContarDiagonalSuperior(ContarDiagonal):
    # clase que herada de la SuperClase ContarDiagonal
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

    def contar_diagonal_isuperior(self) -> int:
        # isuperior significa izquierda superior
        # Este método cuenta las celdas en la dirección izquierda superior desde la posición dada
        condicion = self.condicion
        fila = self.fila
        columna = self.columna
        while condicion:
            fila -= 1
            columna -= 1
            if fila >= 0 and columna >= 0:
                self.diagonales += 1
            else:
                condicion = False

    def contar_diagonal_dsuperior(self) -> int:
        # dsuperior significa derecha superior
        # Este metodo cuenta las celdas en la dirección derecha superior desde la posición dada
        fila = self.fila
        columna = self.columna
        condicion = self.condicion
        while condicion:
            fila -= 1
            columna += 1
            if fila >= 0 and columna < self.columnas_totales:
                self.diagonales += 1
            else:
                condicion = False

    def diagonales_totales(self):
        # Método abtracto heredado y modificado
        self.contar_diagonal_dsuperior()
        self.contar_diagonal_isuperior()
        # Llama a ambos métodos para que cuenten diagonales


class ContarDiagonalInferior(ContarDiagonal):
    # clase que herada de la SuperClase ContarDiagonal
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

    def contar_diagonal_iinferior(self) -> int:
        # iinferior significa izquierda inferior
        # Este metodo cuenta las celdas en la dirección izquierda inferior desde la posición dada
        condicion = self.condicion
        fila = self.fila
        columna = self.columna
        while condicion:
            fila += 1
            columna -= 1
            if fila < self.filas_totales and columna >= 0:
                self.diagonales += 1
            else:
                condicion = False

    def contar_diagonal_dinferior(self) -> int:
        # dinferior significa derecha inferior
        # Esta metodo cuenta las celdas en la dirección derecha inferior desde la posición dada
        condicion = self.condicion
        fila = self.fila
        columna = self.columna
        while condicion:
            fila += 1
            columna += 1
            if fila < self.filas_totales and columna < self.columnas_totales:
                self.diagonales += 1
            else:
                condicion = False

    def diagonales_totales(self):
        # Método abtracto heredado y modificado
        self.contar_diagonal_dinferior()
        self.contar_diagonal_iinferior()
        # Llama a ambos métodos para que cuenten diagonales


class DiagonalesTotales(ContarDiagonalInferior, ContarDiagonalSuperior):
    # Clase con multiherencia, hera de ContarDiagonalInferior y ContarDiagonalSuperior
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

    def contar_diagonales(self):
        # Método encargado de llamar al método diagonales_totales de las superclases de las que
        # herada para que cuenten las diagoanales
        ContarDiagonalInferior.diagonales_totales(self)
        ContarDiagonalSuperior.diagonales_totales(self)


class CeldasAfectadas(ABC):
    # Está corresponderá a la super clase cada revisión (direcciones)
    def __init__(self, tablero, fila: int, columna: int, condicion: bool = True,
                 *args, **kwargs) -> None:
        super().__init__(*args, *kwargs)
        self.tablero = tablero
        self.fila = fila
        self.columna = columna
        self.columnas_totales = len(self.tablero[0])
        self.filas_totales = len(self.tablero)
        self.condicion = condicion  # Se define en True por defecto
        # Se define el atributo celdas en 0, este corresponderá a las celdas afectadas en total
        self._celdas = 0
        # Este valor no incluirá a la celda de la posición dada,
        # por lo que se debe sumar 1 si es necesario

    @property
    # Se define la property encarga de retornar el valor privado de self._celdas
    def celdas(self):
        return self._celdas

    @celdas.setter
    # Se define su metodo setter encargado de modificar el valor privado de self._celdas
    def celdas(self, celda):
        self._celdas = celda
        if self._celdas < 0:
            self._celdas = 0

    @abstractmethod
    def celdas_afectadas_totales(self):
        # Método encargado de llamar a los métodos que cuentan en las direcciones correspondientes
        pass


class CeldasAfectadasHorizontal(CeldasAfectadas):
    # Esta clase herada de la super clase ClaseAfectadas
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

    def celdas_horizontal_derecha(self):
        # Este método está encargado de contar las celdas afectadas
        # En la dirección horizontal hacia la derecha
        fila = self.fila
        columna = self.columna
        condicion = self.condicion
        while condicion:
            if columna+1 < self.columnas_totales:
                columna += 1
                elemento = self.tablero[fila][columna]
                if elemento != 'PP':
                    # Se llama al setter correspondiente
                    self.celdas += 1
                else:
                    condicion = False
            else:
                condicion = False

    def celdas_horizontal_izquierda(self):
        # Este método está encargado de contar las celdas afectadas
        # En la dirección horizontal hacia la izquierda
        fila = self.fila
        columna = self.columna
        condicion = self.condicion
        while condicion:
            if columna-1 >= 0:
                columna -= 1
                elemento = self.tablero[fila][columna]
                if elemento != 'PP':
                    # Se llama al setter correspondiente
                    self.celdas += 1
                else:
                    condicion = False
            else:
                condicion = False

    def celdas_afectadas_totales(self):
        self.celdas_horizontal_derecha()
        self.celdas_horizontal_izquierda()


class CeldasAfectadasVertical(CeldasAfectadas):
    # Esta clase herada de la super clase ClaseAfectadas
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

    def celdas_vertical_superior(self):
        # Este método está encargado de contar las celdas afectadas
        # En la dirección vertical hacia arriba
        fila = self.fila
        columna = self.columna
        condicion = self.condicion
        while condicion:
            if fila-1 >= 0:
                fila -= 1
                elemento = self.tablero[fila][columna]
                if elemento != 'PP':
                    self.celdas += 1
                else:
                    condicion = False
            else:
                condicion = False

    def celdas_vertical_inferior(self):
        # Este método está encargado de contar las celdas afectadas
        # En la dirección vertical hacia abajo
        fila = self.fila
        columna = self.columna
        condicion = self.condicion
        while condicion:
            if fila+1 < self.filas_totales:
                fila += 1
                elemento = self.tablero[fila][columna]
                if elemento != 'PP':
                    self.celdas += 1
                else:
                    condicion = False
            else:
                condicion = False

    def celdas_afectadas_totales(self):
        self.celdas_vertical_superior()
        self.celdas_vertical_inferior()


class CeldasAfectadasReina(CeldasAfectadasHorizontal, CeldasAfectadasVertical):
    # Esta clase posee multiherencia de CeldasAfectadasHorizontal y CeldasAfectadasVertical
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)

    def celdas_afectadas_diagonal_derecha_superior(self):
        # Este método esta encargado de revisar la dirección derecha superior
        # Por lo tanto se le va sumando 1 a la columna y restando 1 a la fila
        fila = self.fila
        columna = self.columna
        condicion = self.condicion
        while condicion:
            fila -= 1
            columna += 1
            if fila >= 0 and columna < self.columnas_totales:
                elemento = self.tablero[fila][columna]
                if elemento != 'PP':
                    # Se llama al método setter
                    self.celdas += 1
                else:
                    condicion = False
            else:
                condicion = False

    def celdas_afectadas_diagonal_derecha_inferior(self):
        # Este método esta encargado de revisar la dirección derecha inferior
        # Por lo tanto se le va sumando 1 a la fila y sumando 1 a la columna
        condicion = self.condicion
        fila = self.fila
        columna = self.columna
        while condicion:
            fila += 1
            columna += 1
            if fila < self.filas_totales and columna < self.columnas_totales:
                elemento = self.tablero[fila][columna]
                if elemento != 'PP':
                    # Se llama al método setter
                    self.celdas += 1
                else:
                    condicion = False
            else:
                condicion = False

    def celdas_afectadas_diagonal_izquierda_superior(self):
        # Este método esta encargado de revisar la dirección izquierda superior
        # Por lo tanto se le va restando 1 a la fila y restando 1 a la columna
        condicion = self.condicion
        fila = self.fila
        columna = self.columna
        while condicion:
            fila -= 1
            columna -= 1
            if fila >= 0 and columna >= 0:
                elemento = self.tablero[fila][columna]
                if elemento != 'PP':
                    # Se llama al método setter
                    self.celdas += 1
                else:
                    condicion = False
            else:
                condicion = False

    def celdas_afectadas_diagonal_izquierda_inferior(self):
        # Este método esta encargado de revisar la dirección izquierda inferior
        # Por lo tanto se le va sumando 1 a la fila y restando 1 a la columna
        condicion = self.condicion
        fila = self.fila
        columna = self.columna
        while condicion:
            fila += 1
            columna -= 1
            if fila < self.filas_totales and columna >= 0:
                elemento = self.tablero[fila][columna]
                if elemento != 'PP':
                    # Se llama al método setter
                    self.celdas += 1
                else:
                    condicion = False
            else:
                condicion = False

    def contar_celdas(self):
        # Se llama a los metodos para cada dirección
        self.celdas_afectadas_diagonal_derecha_inferior()
        self.celdas_afectadas_diagonal_derecha_superior()
        self.celdas_afectadas_diagonal_izquierda_inferior()
        self.celdas_afectadas_diagonal_izquierda_superior()
        # Se llama a las clases padres para que revisen en su dirección correspondiente
        CeldasAfectadasHorizontal.celdas_afectadas_totales(self)
        CeldasAfectadasVertical.celdas_afectadas_totales(self)
