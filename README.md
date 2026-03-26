3. Hafta: Sentetik Veri Analizi Projesi (Sağlık Verileri Simülasyonu)
Bu proje çalışması, modern giyilebilir teknoloji cihazlarından (akıllı saatler, bileklikler vb.) elde edilen günlük fiziksel aktivite verilerini simüle etmek amacıyla kurgulanmıştır. Proje kapsamında üretilen veri seti, rastgelelik içeren ancak istatistiksel olarak Normal Dağılım (Gaussian Distribution) prensiplerine sadık kalan sentetik bir yapıdır. Toplamda 500 farklı kullanıcı gününü temsil eden gözlem birimi içermektedir.

Veri Seti Kurgusu ve Değişkenler:
Üretilen veri setinde, bir bireyin fiziksel performansı ile enerji tüketimi arasındaki ilişkiyi temsil eden iki temel değişken bulunmaktadır:

Gunluk_Adim_Sayisi (Günlük Adım Sayısı):

Açıklama: Kullanıcının 24 saatlik bir periyot içerisinde attığı toplam adım miktarını temsil eder.

İstatistiksel Yapı: Ortalama 2500 adım baz alınarak, toplum genelindeki hareketlilik varyasyonlarını yansıtacak şekilde bir standart sapma ile üretilmiştir.

Birim: Adım

Yakilan_Kalori (Yakılan Kalori Miktarı):

Açıklama: Atılan adımlara bağlı olarak vücudun harcadığı tahmini enerji miktarını temsil eder.

İstatistiksel Yapı: Adım sayısı ile pozitif bir korelasyona sahip olacak şekilde, ortalama 80 kcal civarında yoğunlaşan bir çan eğrisi formunda kurgulanmıştır.

Birim: Kilokalori (kcal)
