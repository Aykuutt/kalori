import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Veriyi oku
df = pd.read_csv('data.csv')

# İki grafiği yan yana göstermek için figür oluşturuyoruz
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# --- 1. Adım Sayısı Grafiği ---
# Önce verinin histogramını (sütun grafiğini) çizelim
ax1.hist(df['Adim_Sayisi'], bins=20, density=True, alpha=0.6, color='skyblue', edgecolor='black')

# Histogramın üzerine ideal çan eğrisini (Normal Distribution) çizelim
mu1, std1 = df['Adim_Sayisi'].mean(), df['Adim_Sayisi'].std()
xmin1, xmax1 = ax1.get_xlim()
x1 = np.linspace(xmin1, xmax1, 100)
# Matematiksel normal dağılım yoğunluk formülü
p1 = (1 / (std1 * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x1 - mu1) / std1) ** 2)
ax1.plot(x1, p1, 'k', linewidth=2, label="Çan Eğrisi")

ax1.set_title(f"Adım Sayısı Dağılımı\nOrtalama: {mu1:.0f}, Std: {std1:.0f}")
ax1.set_xlabel("Adım Sayısı")
ax1.set_ylabel("Yoğunluk")
ax1.legend()


# --- 2. Yakılan Kalori Grafiği ---
ax2.hist(df['Yakilan_Kalori'], bins=20, density=True, alpha=0.6, color='lightgreen', edgecolor='black')

# Histogramın üzerine ideal çan eğrisi çizimi
mu2, std2 = df['Yakilan_Kalori'].mean(), df['Yakilan_Kalori'].std()
xmin2, xmax2 = ax2.get_xlim()
x2 = np.linspace(xmin2, xmax2, 100)
p2 = (1 / (std2 * np.sqrt(2 * np.pi))) * np.exp(-0.5 * ((x2 - mu2) / std2) ** 2)
ax2.plot(x2, p2, 'k', linewidth=2, label="Çan Eğrisi")

ax2.set_title(f"Yakılan Kalori Dağılımı\nOrtalama: {mu2:.1f}, Std: {std2:.1f}")
ax2.set_xlabel("Yakılan Kalori")
ax2.set_ylabel("Yoğunluk")
ax2.legend()


# Grafikleri düzgün yerleştirelim
plt.tight_layout()

# Resmi png dosyası olarak kaydedelim
plt.savefig('dagilim_grafikleri.png', dpi=300)
print("Grafikler 'dagilim_grafikleri.png' adıyla kaydedildi!")

# Grafiği ekranda gösterelim
plt.show()
