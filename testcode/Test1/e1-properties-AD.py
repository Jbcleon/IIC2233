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
    Deportivos = [barato, super_caro]

    for deportivo in Deportivos:
        print(f'Atributos de {deportivo.modelo}')
        print(f'Modelo: {deportivo.modelo}')
        print(f'Marca: {deportivo.marca}')
        print(f'Patente: {deportivo.patente}')
        print(f'Precio: {deportivo._precio}')
        print(f'Fecha de compra: {deportivo.fecha_de_compra}')
        print(f'Despreciacion acumulada: {deportivo.depreciacion_acumulada}')
        deportivo.adquisicion()
        print('\n')
