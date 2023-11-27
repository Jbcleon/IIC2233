import api
import requests


class Yolanda:

    def __init__(self, host, port):
        self.base = f"http://{host}:{port}"
        self.regex_validador_fechas = "^(\d{1,2})\s+de\s+[a-zA-Z]+\s+de\s+(\d{2}|19\d{2}|20\d{2})$"
        self.regex_extractor_signo = '^(?:Los|Las)\s+(\w+[sS])\s+pueden\s+(.+\.$)'

    def saludar(self) -> dict:
        solicitud = requests.get(f'{self.base}/')
        data = solicitud.json()
        return {'status-code': solicitud.status_code, 'saludo': data['result']}

    def verificar_horoscopo(self, signo: str) -> bool:
        solicitud = requests.get(f'{self.base}/signos')
        data = solicitud.json()
        return signo in data['result']

    def dar_horoscopo(self, signo: str) -> dict:
        parametros = {"signo": signo}
        solicitud = requests.get(f"{self.base}/horoscopo", params=parametros)
        data = solicitud.json()
        return {"status-code": solicitud.status_code, "mensaje": data["result"]}

    def dar_horoscopo_aleatorio(self) -> dict:
        solicitud1 = requests.get(f"{self.base}/aleatorio")
        data1 = solicitud1.json()
        if solicitud1.status_code == 200:
            enlace = data1["result"]
            solicitud2 = requests.get(enlace)
            data2 = solicitud2.json()
            return {"status-code": solicitud2.status_code, "mensaje": data2["result"]}
        else:
            return {"status-code": solicitud1.status_code, "mensaje": data1["result"]}

    def agregar_horoscopo(self, signo: str, mensaje: str, access_token: str) -> str:
        header = {"Authorization": access_token, }
        data = {"signo": signo, "mensaje": mensaje}
        solicitud = requests.post(
            f"{self.base}/update", headers=header, data=data)
        response = solicitud.json()
        if solicitud.status_code == 401:
            return "Agregar horóscopo no autorizado"
        elif solicitud.status_code == 400:
            return response["result"]
        else:
            return "La base de YolandAPI ha sido actualizada"

    def actualizar_horoscopo(self, signo: str, mensaje: str, access_token: str) -> str:
        header = {"Authorization": access_token, }
        data = {"signo": signo, "mensaje": mensaje}
        solicitud = requests.put(
            f"{self.base}/update", headers=header, data=data)
        response = solicitud.json()
        status_code = solicitud.status_code
        if status_code == 401:
            return "Editar horóscopo no autorizado"
        elif status_code == 400:
            return response["result"]
        else:
            return "La base de YolandAPI ha sido actualizada"

    def eliminar_signo(self, signo: str, access_token: str) -> str:
        header = {"Authorization": access_token, }
        data = {"signo": signo}
        solicitud = requests.delete(
            f"{self.base}/remove", headers=header, data=data)
        response = solicitud.json()
        if solicitud.status_code == 401:
            return "Eliminar signo no autorizado"
        elif solicitud.status_code == 400:
            return response["result"]
        else:
            return "La base de YolandAPI ha sido actualizada"


if __name__ == "__main__":
    HOST = "localhost"
    PORT = 4444
    DATABASE = {
        "acuario": "Hoy será un hermoso día",
        "leo": "No salgas de casa.... te lo recomiendo",
    }
    thread = api.Server(HOST, PORT, DATABASE)
    thread.start()

    yolanda = Yolanda(HOST, PORT)
    print(yolanda.saludar())
    print(yolanda.dar_horoscopo_aleatorio())
    print(yolanda.verificar_horoscopo("acuario"))
    print(yolanda.verificar_horoscopo("pokemon"))
    print(yolanda.dar_horoscopo("acuario"))
    print(yolanda.dar_horoscopo("pokemon"))
    print(yolanda.agregar_horoscopo("a", "aaaaa", "pepaiic2233"))
    print(yolanda.dar_horoscopo("a"))
