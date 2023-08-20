class Campo:
    def __init__(self, arriendo, costos_variables, hectarias):
        self.arriendo = arriendo
        self.costos_variables = costos_variables
        self.hectarias = hectarias
        self.utilidad = 0
        self.costo = 0
        self.beneficio = 0

    def calcular_beneficio(self):
        pass

    def calcular_costo(self):
        pass

    def calcular_utilidad(self):
        self.utilidad = self.calcular_beneficio()-self.calcular_costo()
        return self.utilidad

    def __add__(self, campo):
        return self.utilidad + campo.utilidad
        pass


class CampoPapas(Campo):
    def __init__(self, maquinaria,  arriendo, costos_variables, hectarias):
        super().__init__(arriendo, costos_variables, hectarias)
        self.maquinaria = maquinaria

    def calcular_beneficio(self):
        self.beneficio = 10*self.hectarias
        return self.beneficio

    def calcular_costo(self):
        self.costo = 5 * self.hectarias + self.costos_variables ** 2 + \
            self.maquinaria * 10 + self.arriendo
        return self.costo


class CampoArandanos(Campo):
    def __init__(self, sueldos_temporeros,  arriendo, costos_variables, hectarias):
        super().__init__(arriendo, costos_variables, hectarias)
        self.sueldos_temporeros = sueldos_temporeros

    def calcular_beneficio(self):
        self.beneficio = 8 * self.hectarias + 2000
        return self.beneficio

    def calcular_costo(self):
        self.costo = 2 * self.hectarias + 7 * self.costos_variables + \
            self.sueldos_temporeros + self.arriendo
        return self.costo


if __name__ == "__main__":
    campo_papas = CampoPapas(1220, 600, 15, 5500)
    campo_arandanos = CampoArandanos(1200, 600, 200, 4000)
    utilidad_campo1 = campo_papas.calcular_utilidad()
    utilidad_campo2 = campo_arandanos.calcular_utilidad()
    print(f'la utilidad del campo de papas es {utilidad_campo1} ')
    print(f'la utilidad del campo de arandanos es {utilidad_campo2}')
    utilidad_total = campo_papas + campo_arandanos
    print(f'la utilidad total es de {utilidad_total}')
