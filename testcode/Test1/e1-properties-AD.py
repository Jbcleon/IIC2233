class Deportivo:

    def __init__(self, modelo, marca, patente, precio, fecha_de_compra):
        self.modelo = modelo
        self.marca = marca
        self.patente = patente
        self._precio = precio
        self.fecha_de_compra = fecha_de_compra

    def adquisicion(self):
        print(f'Auto adquirido el: {self.fecha_de_compra}')

    @property
    def depreciacion_acumulada(self):
        return (self._precio/10)*(2023-self.fecha_de_compra)


if __name__ == "__main__":
    barato = Deportivo('Barato', 'DCC', 'ING123', 100, 2012)
    super_caro = Deportivo('SuperCaro', 'DCC', 'IIC2233', 10000, 2017)

    print('Atributos de barato')
    print(f'Modelo: {barato.modelo}')
    print(f'Marca: {barato.marca}')
    print(f'Patente: {barato.patente}')
    print(f'Precio: {barato._precio}')
    print(f'Fecha de compra: {barato.fecha_de_compra}')
    print(f'Despreciacion Acumulada: {barato.depreciacion_acumulada}')
    print('\n')
    print('Atributos de super_caro')
    print(f'Modelo: {super_caro.modelo}')
    print(f'Marca: {super_caro.marca}')
    print(f'Patente: {super_caro.patente}')
    print(f'Precio: {super_caro._precio}')
    print(f'Fecha de compra: {super_caro.fecha_de_compra}')
    print(f'Despreciacion Acumulada: {super_caro.depreciacion_acumulada}')
