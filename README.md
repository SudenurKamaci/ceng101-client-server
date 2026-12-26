\#CENG101 Istemci-Sunucu Toplama Uygulamasi



SUDENUR KAMACI 

250444012

\##Calistirma

1\. Bir terminalde python server.py çalıştır, sunucu bağlantı beklesin.

2\. Başka bir terminalde python client.py çalıştır, sayıları gir.

\##Soket Fonksiyonlari

• bind: Oluşturulan soketi, ağ üzerinde dinleme yapacağı belirli bir IP adresi ve port numarasıyla eşleştirerek sabitler.

• listen: Soketi pasif moda geçirerek istemcilerden gelecek bağlantı taleplerini beklemeye ve kuyruğa almaya hazır hale getirir.

• accept: Kuyrukta bekleyen bir bağlantı isteğini onaylar ve o istemciyle veri alışverişi yapılabilmesi için özel bir yeni soket oluşturur,yeni soketin yanında istemcinin adresini de döndürüyor.

\##Deneyler

\###Deney 1:Sunucu kapaliyken istemci

Sunucu çalışmadığı sırada bağlanmaya çalışıldığında ConnectionRefusedError hatası alınır. Bu hata, hedef makinenin gelen bağlantı isteğini reddettiğini gösterir.

\###Deney 2:

Sunucu mesgulken ikinci istemci

Sunucu başka bir istemciyle meşgul olduğu için ikinci istemcinin bağlantısı kuyrukta bekledi, ama sunucu onu kabul etmediği için istemci sessizce bekledi. Sunucu kapatıldığında bu bağlantı kesildi ve istemci tarafında ConnectionResetError hatası oluştu.



