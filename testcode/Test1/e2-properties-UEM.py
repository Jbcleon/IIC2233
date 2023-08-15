# Un error misterioso
# Encontrar error

'''class Misterio:
    def __init__(self, atributo):
        self._atributo = atributo
    
    @property
    def atributo(self):
        return self.atributo
    
    @atributo.setter
    def atributo(self, valor):
        if valor % 2 == 1: 
            self.atributo = valor + 1
        else:
            self.atributo = valor
        
if __name__ == "__main__":
    misterio = Misterio(1)
    misterio.atributo += 1'''

# El error está en la linea 10-15-17 ya que el self.atributo debe ser self._atributo en todas


class Misterio:
    def __init__(self, atributo):
        self._atributo = atributo

    @property
    def atributo(self):
        return self._atributo

    @atributo.setter
    def atributo(self, valor):
        if valor % 2 == 1:
            self._atributo = valor + 1
        else:
            self._atributo = valor


if __name__ == "__main__":
    misterio = Misterio(1)
    misterio.atributo += 1
