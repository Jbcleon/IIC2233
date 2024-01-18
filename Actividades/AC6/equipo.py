from collections import defaultdict, deque


def bfs(grafo, inicio):
    visitados = []
    queue = deque([inicio])

    while len(queue) > 0:
        vertice = queue.popleft()
        if vertice in visitados:
            continue
        visitados.append(vertice)
        for vecino in grafo[vertice]:
            if vecino not in visitados:
                queue.append(vecino)
    return visitados


def bfs_encontrar_camino(grafo, inicio, fin):
    por_visitar = set()
    queue = deque([(inicio, (inicio,))])

    while len(queue) > 0:
        nodo, camino_recorrido = queue.popleft()
        if nodo == fin:
            return camino_recorrido
        for vecino in grafo[nodo]:
            if vecino not in por_visitar:
                por_visitar.add(vecino)
                queue.append((vecino, camino_recorrido + (vecino,)))
    return None


class Jugador:
    def __init__(self, nombre: str, velocidad: int) -> None:
        self.nombre = nombre
        self.velocidad = velocidad

    def __repr__(self) -> None:
        return f'Jugador: {self.nombre}, Velocidad: {self.velocidad}'


class Equipo:
    def __init__(self) -> None:
        self.jugadores = dict()
        self.dict_adyacencia = defaultdict(list)

    def agregar_jugador(self, id_jugador: int, jugador: Jugador) -> bool:
        if id_jugador not in self.jugadores.keys():
            self.jugadores[id_jugador] = jugador
            return False
        else:
            return True

    def agregar_vecinos(self, id_jugador: int, vecinos: list[int]) -> int:
        if id_jugador not in self.jugadores.keys():
            self.dict_adyacencia[id_jugador]
            return -1
        else:
            contador = 0
            for elemento in vecinos:
                if elemento not in self.dict_adyacencia[id_jugador]:
                    self.dict_adyacencia[id_jugador].append(elemento)
                    contador += 1
            return contador

    def peor_amigo(self, id_jugador: int) -> Jugador:
        if not len(self.dict_adyacencia[id_jugador]):
            return None
        else:
            velocidad_jugador = self.jugadores[id_jugador].velocidad
            diferencia = 0
            id_peor_amigo = ''
            for id_vecino in self.dict_adyacencia[id_jugador]:
                velocidad_vecino = self.jugadores[id_vecino].velocidad
                if abs(velocidad_jugador-velocidad_vecino) > diferencia:
                    diferencia = abs(velocidad_jugador-velocidad_vecino)
                    id_peor_amigo = id_vecino
            return self.jugadores[id_peor_amigo]

    def mejor_compañero(self, id_jugador: int) -> Jugador:
        if len(self.jugadores.keys()) == 1:
            return None
        else:
            velocidad_jugador = self.jugadores[id_jugador].velocidad
            diferencia = float('inf')
            id_mejor_amigo = ''
            for id_vecino in self.jugadores.keys():
                if id_vecino != id_jugador:
                    velocidad_vecino = self.jugadores[id_vecino].velocidad
                    if abs(velocidad_jugador-velocidad_vecino) < diferencia:
                        diferencia = abs(velocidad_jugador-velocidad_vecino)
                        id_mejor_amigo = id_vecino
            return self.jugadores[id_mejor_amigo]

    def mejor_conocido(self, id_jugador: int) -> Jugador:
        vel_jugador = self.jugadores[id_jugador].velocidad
        diccionario = {}
        grafo = self.dict_adyacencia
        caminos = bfs(grafo, id_jugador)
        caminos.remove(id_jugador)
        if len(caminos) == 0:
            return None
        else:
            for id_vecino in caminos:
                conocido = self.jugadores[id_vecino]
                diferencia = abs(vel_jugador - conocido.velocidad)
                diccionario[conocido] = diferencia
            valor_maximo = min(diccionario.items(), key=lambda x: x[1])
            return valor_maximo[0]

    def distancia(self, id_jugador_1: int, id_jugador_2: int) -> int:
        camino = bfs_encontrar_camino(
            self.dict_adyacencia, id_jugador_1, id_jugador_2)
        if camino == None:
            return -1
        else:
            camino = list(camino)
            camino.remove(id_jugador_1)
            return len(camino)


if __name__ == '__main__':
    equipo = Equipo()
    jugadores = {
        0: Jugador('Ana', 1),
        1: Jugador('Antonio', 3),
        2: Jugador('Alfredo', 6),
        3: Jugador('Ariel', 10)
    }
    adyacencia = {
        0: [1],
        1: [0, 2],
        2: [1],
    }
    for idj, jugador in jugadores.items():
        equipo.agregar_jugador(id_jugador=idj, jugador=jugador)
    for idj, vecinos in adyacencia.items():
        equipo.agregar_vecinos(id_jugador=idj, vecinos=vecinos)

    print(f'El peor amigo de Antonio es {equipo.peor_amigo(1)}')
    print(f'El mejor compañero de Ana es {equipo.mejor_compañero(0)}')
    print(f'El mejor conocido de Alfredo es {equipo.mejor_conocido(2)}')
    print(f'La distancia entre Alfredo y Ana es {equipo.distancia(2, 0)}')
    print(f'La distancia entre Antonio y Ariel es {equipo.distancia(1, 3)}')
    print(f'La distancia entre Antonio y Amalia es {equipo.distancia(1, 5)}')
