import socket

HOST = "127.0.0.1"
PORT = 5000

# 1. İstemci soketini oluştur ve sunucuya bağlan
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

try:
    # 2. Sunucudan veri almayı tekrarlayan döngü
    while True:
        data = client_socket.recv(1024)
        if not data:
            break

        mesaj = data.decode("utf-8")

        # 3. Gelen mesajı ekrana yaz
        print(mesaj, end="")

        # 4. Mesaj "gir:" ile bitiyorsa kullanıcıdan cevap al ve gönder
        if mesaj.rstrip().endswith("gir:"):
            cevap = input()
            client_socket.sendall(cevap.encode("utf-8"))

        # 6. Sonuç mesajı geldiğinde döngüden çık
        if mesaj.startswith("Sonuç:") or mesaj.startswith("Hata:"):
            print()
            break

finally:
    # Bağlantıyı kapat
    client_socket.close()