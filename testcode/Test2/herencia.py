class Auto:

    def __init__(self, marca, modelo, año, color, km):
        self.marca = marca
        self.modelo = modelo
        self.año = año
        self.color = color
        self._kilometraje = km
        self._dueño = None

    def conducir(self, kms):
        print(f"Conduciendo {kms} kilómetros")
        self._kilometraje += kms

    def vender(self, nuevo_dueño):
        self._dueño = nuevo_dueño
        print(f"Auto vendido a {nuevo_dueño}")

    def leer_odometro(self):
        return self._kilometraje


class FurgónEscolar(Auto):  # Aquí se marca de donde hereda
    """Subclase de Auto"""

    def __init__(self, marca, modelo, año, color, kms):
        # Para inicializar algunos datos en la clase madre, llamamos explícitamente
        # al __init__ de esa clase. Por ahora lo llamaremos usando la clase padre,
        # pero más adelante veremos una mejor forma de hacerlo, y es entregándole
        # a python la responsabilidad de encontrar la clase que debe ser llamada
        # a continuación
        Auto.__init__(self, marca, modelo, año, color, kms)
        # Este atributo existe únicamente para objetos de tipo FurgonEscolar,
        # pero no para todos los objetos de clase Auto
        self.niños_y_niñas = []

    # inscribir_niño_o_niña es un método específico de esta subclase.
    def inscribir_niño_o_niña(self, niño_o_niña):
        self.niños_y_niñas.append(niño_o_niña)


furgón = FurgónEscolar('Kia', 'Sportage', 2000, "Blanco", 135000)
print(f"Marca: {furgón.marca}")
print(f"Modelo: {furgón.modelo}")
print(f"Color: {furgón.color}")
furgón.conducir(5)
print(f"Kilometraje: {furgón.leer_odometro()}")
furgón.inscribir_niño_o_niña('Benjita')
furgón.inscribir_niño_o_niña('Enzito')
furgón.inscribir_niño_o_niña('Danielita')
furgón.inscribir_niño_o_niña('Dantito')
print(f"Infantes: {furgón.niños_y_niñas}")
