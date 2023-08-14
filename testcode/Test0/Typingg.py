from __future__ import annotations
from typing import Union, Callable, List, Optional


def dividir_numeros(numerador: Union[int, float], denominador: Union[int, float]) -> float:
    return numerador/denominador


print(dividir_numeros(4, 5))

funcion_dividir: Callable[[Union[int, float],
                           Union[int, float]], float] = dividir_numeros
print(funcion_dividir(1.0, 2))

lista: List[int] = [1, 2, 3, 4, 5]

variable_numerica: int = 23
variable_numerica = 'ola'


class NuevaPersona:
    def __init__(self: NuevaPersona) -> None:
        self.bff: Optional[NuevaPersona] = None

    def asignar_bff(self: NuevaPersona, otro: NuevaPersona) -> None:
        self.bff = otro
