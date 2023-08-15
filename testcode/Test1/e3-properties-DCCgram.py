class DCCgram:
    def __init__(self):
        self.usuarios = []

    def agregar(self, nuevo_usuario):
        usernames = []
        for usuario in self.usuarios:
            usernames.append(usuario._username)
        verifiacion = [
            nuevo_usuario.username,
            nuevo_usuario.mail,
            nuevo_usuario.edad,
            nuevo_usuario.rut]
        if None not in verifiacion and nuevo_usuario._username not in usernames:
            self.usuarios.append(nuevo_usuario)

    def mostrar_usernames(self):
        if len(self.usuarios) != 0:
            for usuario in self.usuarios:
                print(usuario.username)
        else:
            print('No existen usuarios en la lista usuarios')

    def lista_usernames(self):
        usernames = []
        for usuario in self.usuarios:
            usernames.append(usuario.username)
        return usernames


class Usuario:
    def __init__(self, username, mail, edad, rut):
        # Así validamos de inmediato los atributos
        self.__username = None
        self.__mail = None
        self.__edad = None
        self.__rut = None
        self._username = username
        self._mail = mail
        self._edad = edad
        self._rut = rut

    @property
    def username(self):
        self.__username = self._username
        return self.__username

    @username.setter
    def username(self, value):
        self._username = value
        self.__username = self._username
        return self.__username

    @property
    def mail(self):
        if 'uc.cl' in self._mail:
            self.__mail = self._mail
        return self.__mail

    @mail.setter
    def mail(self, value):
        if 'uc.cl' in value:
            self._mail = value
            self.__mail = self._mail
        return self.__mail

    @property
    def edad(self):
        if self._edad >= 18:
            self.__edad = self._edad
        return self.__edad

    @edad.setter
    def edad(self, value):
        if value >= 18:
            self._edad = value
            self.__edad = self._edad
        return self.__edad

    @property
    def rut(self):
        contador = 0
        for letra in self._rut:
            if letra == '-':
                contador += 1
        if contador == 1 and len(self._rut) <= 10:
            self.__rut = self._rut
        return self.__rut

    @rut.setter
    def rut(self, value):
        contador = 0
        for letra in value:
            if letra == '-':
                contador += 1
        if contador == 1 and len(value) <= 10:
            self._rut = value
            self.__rut = self._rut
        return self.__rut

    def __str__(self) -> str:
        return 'ola'


if __name__ == "__main__":
    dcc_gram = DCCgram()
    u1 = Usuario('usuario1', 'usuario1@uc.cl', 17, '00000-0')
    u2 = Usuario('usuario2', 'usuario2@uc.cl', 19, '00000')
    u3 = Usuario('usuario3', 'usuario1@gmail.cl', 19, '00001-0')
    u4 = Usuario('usuario4', 'usuario4@uc.cl', 18, '00002-0')

    dcc_gram.agregar(u1)
    dcc_gram.agregar(u2)
    dcc_gram.agregar(u3)
    dcc_gram.agregar(u4)
    # Si todo ha salido bien, solo user 4 debería estar en la lista
    # ¿Qué método deberias implementar para poder verlo en la lista?

    dcc_gram.mostrar_usernames()
    print(dcc_gram.lista_usernames())
