import socket
serverAddress = "localhost"
serverPort = 9999

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

sock.bind(((serverAddress, serverPort)))
sock.listen()
sock_cliente, address = sock.accept()
