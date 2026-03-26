import pandas as pd
import numpy as np

# Daha tutarlı sonuçlar için rastgelelik tohumu (seed) ayarlayalım
np.random.seed(42)

# Kişi sayısı
kisi_sayisi = 500

# 1. Sütun: ID (1'den 500'e kadar)
id_sutunu = np.arange(1, kisi_sayisi + 1)

# 2. Sütun: Adım Sayısı (Normal Dağılım)
# Ortalama: 2500, Standart Sapma: 166.67 (3-sigma kuralına göre verilerin %99.7'si 2000-3000 arasına düşer)
adim_sayisi = np.random.normal(loc=2500, scale=166.67, size=kisi_sayisi)
# Sınırların dışına çıkan nadir değerler olursa onları 2000 ve 3000'e sabitleyelim ve tam sayı yapalım
adim_sayisi = np.clip(adim_sayisi, 2000, 3000).astype(int)

# 3. Sütun: Yakılan Kalori (Normal Dağılım)
# Ortalama: 90, Standart Sapma: 10 (3-sigma kuralına göre verilerin %99.7'si 60-120 arasına düşer)
yakilan_kalori = np.random.normal(loc=90, scale=10, size=kisi_sayisi)
# Sınırların dışına çıkan değerleri 60 ve 120 arasına sabitleyelim ve virgülden sonra 2 basamaklı yapalım
yakilan_kalori = np.clip(yakilan_kalori, 60, 120).round(2)

# Verileri bir DataFrame (Tablo) yapısında birleştirelim
df = pd.DataFrame({
    'ID': id_sutunu,
    'Adim_Sayisi': adim_sayisi,
    'Yakilan_Kalori': yakilan_kalori
})

# Veriyi 'data.csv' adıyla kaydedelim
df.to_csv('data.csv', index=False)

print("Veri oluşturma işlemi tamamlandı! 'data.csv' dosyası başarıyla kaydedildi.")
# Dağılım hakkında bilgi veren kısa bir istatistik yazdıralım
print("\nOluşturulan verinin istatistikleri:")
print(df.describe())
