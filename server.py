#Sunucu programi
import socket
sunucu = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sunucu.bind(("127.0.0.1", 5000)) 
sunucu.listen(1)
baglanti, istemci_adresi = sunucu.accept()
