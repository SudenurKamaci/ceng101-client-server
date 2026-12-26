import socket

istemci = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
istemci.connect(("127.0.0.1", 5000))
veri = istemci.recv(1024)
print(veri.decode("utf-8"))
istemci.close()
