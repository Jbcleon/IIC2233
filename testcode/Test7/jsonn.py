from datetime import datetime
from itertools import count
from json import dumps, loads, JSONEncoder


class Persona:
    id = count()

    def __init__(self, nombre, edad, estado_civil):
        self.nombre = nombre
        self.edad = edad
        self.estado_civil = estado_civil
        self.id_ = next(self.id)


p = Persona("Juan", 35, "Soltero")

json_string = dumps(p.__dict__)
print("Datos en formato JSON:", type(json_string), json_string)

json_deserializado = loads(json_string)
print("Datos en formato Python:", type(json_deserializado), json_deserializado)


# Para utilizar JSONEncode se debe crear una clase que herede de este módulo y cambiar el método default
print('########################################', '\n')


class PersonaEncoder(JSONEncoder):

    def default(self, obj):
        """Serializa en forma personalizada el objeto de tipo Persona"""
        if isinstance(obj, Persona):
            return {
                "Persona_id": obj.id_,
                "nombre": obj.nombre,
                "edad": obj.edad,
                "estado_civil": obj.estado_civil,
                "ano_nacimiento": datetime.now().year - obj.edad,
            }
        # Mantenemos la serialización por defecto para otros tipos
        return super().default(obj)


# Creamos tres instancias
p1 = Persona("Juanita", 37, "Soltera")
p2 = Persona("Jorge", 33, "Casado")
p3 = Persona("Mariela", 24, "Soltera")

# Podemos serailizar por el método normal
json_string = dumps(p1.__dict__)
print(json_string, type(json_string), '\n')

# Luego oara serializar usando el método personalizado
json_string = dumps(p1, cls=PersonaEncoder)
print(json_string, type(json_string))
