import socket
# socket(family, type)

# Se utiliza socket.AF_INET para definir la familia en este caso tipo de ip IPv4
# Se utliza socket.SOCK_STREM para definir el protocolo de trasnporte en este caso TCP


'''Para conectarse a un servidor TCP utulizamos el método connect((host y port))'''

'''tambien opcionalmente en vez de escribir la ip podemos entregar el hostname'''


sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = "iic2333.ing.puc.cl"
port = 80

try:
    sock.connect((host, port))
    sock.sendall(
        'GET / HTTP/1.1\nHost: iic2333.ing.puc.cl\n\n'.encode('utf-8'))
    data = sock.recv(4096)
    print(data.decode('utf-8'))
except ConnectionError as e:
    # ConnectionError es la clase base de BrokenPipeError, ConnectionAbortedError,
    # ConnectionRefusedError y ConnectionResetError
    print("Ocurrió un error.")
finally:
    # ¡No olvidemos cerrar la conexión!
    sock.close()
