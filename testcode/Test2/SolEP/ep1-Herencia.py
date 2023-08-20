# Intento de influencer
from os import path


class Usuario:
    def __init__(self, user, comentarios, likes):
        self.user = user
        self.comentarios = comentarios
        self.likes = likes


# Completar y modificar si es necesario
class Muser(Usuario):
    def __init__(self, user, comentarios, likes, shared):
        # Completar
        super().__init__(user, comentarios, likes)
        self.shared = shared
        self._alcance = self.comentarios*2 + self.likes

    @property
    def alcance(self):
        return self._alcance

    @alcance.setter
    def alcance(self, shared):
        if shared < 159:
            self._alcance *= -1


class Viner(Usuario):
    def __init__(self, user, comentarios, likes, saved):
        super().__init__(user, comentarios, likes)
        self.saved = saved
        self._alcance = self.likes + self.comentarios

    @property
    def alcance(self):
        return self._alcance

    @alcance.setter
    def alcance(self, saved):
        if saved < 354:
            self._alcance /= 2


class TikToker(Usuario):
    def __init__(self, user, comentarios, likes, views):
        super().__init__(user, comentarios, likes)
        self.views = views
        self._alcance = self.likes*4-self.comentarios

    @property
    def alcance(self):
        return self._alcance

    @alcance.setter
    def alcance(self, views):
        if views < 247:
            self._alcance *= -3


musers = []
viners = []
tiktokers = []
with open(path.join("data", "influencers.csv")) as archivo:
    archivo.readline()
    for linea in archivo:
        usuario, comentarios, likes, extra, influencer = linea.strip().split(",")
        if influencer == "muser":
            musers.append(
                Muser(usuario, int(comentarios), int(likes), int(extra)))
        elif influencer == "viner":
            viners.append(
                Viner(usuario, int(comentarios), int(likes), int(extra)))
        else:
            tiktokers.append(TikToker(usuario, int(
                comentarios), int(likes), int(extra)))


print(' ')
for muser in musers:
    muser.alcance = muser.shared
for viner in viners:
    viner.alcance = viner.saved
for tiktoker in tiktokers:
    tiktoker.alcance = tiktoker.views


def popularidad(influencers):
    suma = 0
    for influencer in influencers:
        suma += influencer.alcance
    promedio = suma / len(influencers)
    return promedio


popularidad_final = [(popularidad(musers), "Muser"), (popularidad(viners), "Viners"),
                     (popularidad(tiktokers), "TikToker")]
popularidad_final.sort(reverse=True)
decision = popularidad_final[0][1]
print(decision)
