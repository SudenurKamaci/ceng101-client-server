import socket

# 1. Sunucu soketini oluştur (TCP)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Adres ve port bilgisi
HOST = "127.0.0.1"
PORT = 5000

server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"Sunucu {HOST}:{PORT} adresinde bağlantı bekliyor...")

# 2. İstemci bağlantısını kabul et
conn, addr = server_socket.accept()
print(f"Bağlantı kuruldu: {addr}")

try:
    # 3. Birinci sayıyı iste ve al
    conn.sendall("Birinci sayıyı gir: ".encode("utf-8"))
    data1 = conn.recv(1024).decode("utf-8").strip()
    sayi1 = int(data1)

    # 4. İkinci sayıyı iste ve al
    conn.sendall("İkinci sayıyı gir: ".encode("utf-8"))
    data2 = conn.recv(1024).decode("utf-8").strip()
    sayi2 = int(data2)

    # 5. Toplama işlemini yap ve sonucu gönder
    toplam = sayi1 + sayi2
    sonuc_mesaji = f"Sonuç: {toplam}"
    conn.sendall(sonuc_mesaji.encode("utf-8"))
    print(f"İşlem tamamlandı: {sayi1} + {sayi2} = {toplam}")

except ValueError:
    conn.sendall("Hata: Lütfen geçerli bir tam sayı girin.".encode("utf-8"))

finally:
    # 6. Bağlantıyı ve sunucuyu kapat
    conn.close()
    server_socket.close()