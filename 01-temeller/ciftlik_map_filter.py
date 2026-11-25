kayitlar = ["Sarıkız:28.5", "Benekli:31.0", "Karaca:19.5", "Papatya:22.0",
            "Menekşe:14.0", "Kınalı:24.5", "Yıldız:33.5", "Boncuk:21.0"]
# her kayıt "inek adı:günlük süt (litre)"

#%% Soru 1: map + lambda ile sadece litreleri sayı (float) olarak çıkar
# Beklenen: [28.5, 31.0, 19.5, 22.0, 14.0, 24.5, 33.5, 21.0]

sut = list(map(lambda s: float(s.split(":")[1]), kayitlar))
print(sut)






#%% Soru 2: map + lambda ile sadece inek adlarını çıkar
# Beklenen: ['Sarıkız', 'Benekli', 'Karaca', 'Papatya', 'Menekşe', 'Kınalı', 'Yıldız', 'Boncuk']

ad = list(map(lambda s: s.split(":")[0], kayitlar))
print(ad)


#%% Soru 3: filter + lambda ile günlük sütü 25 litre VE ÜSTÜ olan kayıtları bul
# Dikkat: sonuç litre listesi değil, kayıtların kendisi (ad:litre) olmalı
# Beklenen: ['Sarıkız:28.5', 'Benekli:31.0', 'Yıldız:33.5']

yirmi_bes_litre_ustu = list(filter(lambda sut: float(sut.split(":")[1]) >= 25, kayitlar))
print(yirmi_bes_litre_ustu)




#%% Soru 4: Sütü 20 litrenin ALTINDA olan ineklerin sadece ADLARI
# İpucu: iki adım var, önce ayıkla (filter), sonra dönüştür (map).
# Bir adımın sonucunu diğerine ver: ister ara değişkenle, ister iç içe.
# Beklenen: ['Karaca', 'Menekşe']

yirmi_litre_alti = list(map(lambda x: x.split(":")[0], filter(lambda sut: float(sut.split(":")[1]) < 20, kayitlar)))      #acaba olur mu dedim bunun işe yarayacağını hiç düşünmezdim
print(yirmi_litre_alti)




#%% Soru 5: ortalama_sut fonksiyonu
# Kayıt listesini alır, ortalama günlük sütü 2 basamağa yuvarlayıp döndürür.
# Litreleri içeride map + lambda ile çıkar; toplamı bildiğin yolla hesapla.
# plan: ortalama sut fonksiyonunu oluştur map lambda ile litreleri çıkar bir deddğişkende toplayıp değişkeni liste uzunluguna böl

# Beklenen:
# print(ortalama_sut(kayitlar))                          -> 24.25
# print(ortalama_sut(["Ceylan:11.0", "Nazlı:18.0"]))     -> 14.5


def ortalama_sut(kayitlar):
    toplam = 0
    litreler = list(map(lambda s: float(s.split(":")[1]), kayitlar))
    for sut in litreler:
        toplam += sut
    ortalama = toplam / len(litreler)
    return round(ortalama, 2)


def ortalama_sut2(kayitlar):
    litreler = list(map(lambda s: float(s.split(":")[1]), kayitlar))
    ortalama = sum(litreler) / len(litreler)
    return round(ortalama, 2)

print(ortalama_sut2(kayitlar))
print(ortalama_sut2(["Ceylan:11.0", "Nazlı:18.0"]))
print(ortalama_sut2(["A:10.0", "B:10.0", "C:11.0"]))   # beklenen: 10.33

