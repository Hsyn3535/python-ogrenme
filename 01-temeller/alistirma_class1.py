#%% Soru 1 (#25): sinif niteligi, __init__ ve metot
# YemDeposu adinda bir sinif yaz.
# - Sinif niteligi: isletme = "Köy Çiftliği"
# - __init__ dort sey alsin: ad, yem_turu, kapasite, mevcut (kg)
# - durum() metodu asagidaki cumleyi print ETMESIN, RETURN etsin.


class YemDeposu():
    isletme = "Köy Çiftliği"
    
    def __init__(self, ad, yem_turu, kapasite, mevcut):
        self.ad = ad
        self.yem_turu = yem_turu
        self.kapasite = kapasite
        self.mevcut = mevcut
    
    def durum(self):
        return f"{self.ad} deposunda {self.mevcut} kg {self.yem_turu} var (kapasite {self.kapasite} kg)"






silo1 = YemDeposu("Silo 1", "mısır silajı", 5000, 3200)
print(silo1.isletme)
print(silo1.durum())

# Beklenen cikti:
# Köy Çiftliği
# Silo 1 deposunda 3200 kg mısır silajı var (kapasite 5000 kg)


#%% Soru 2 (#26): niteligi degistiren metot
# Soru 1'deki sinifi bu hucreye kopyala, iki metot ekle:
# - bos_yer(): kapasiteden mevcudu cikarip RETURN etsin.
# - yem_ekle(miktar): yem sigiyorsa mevcudu artirsin ve mesaj yazsin;
#   sigmiyorsa mevcuda DOKUNMADAN "yer yetmiyor" mesaji yazsin.
#   Iki mesajdaki bos yer rakamini da bos_yer() metodunu cagirarak al.


class YemDeposu():
    isletme = "Köy Çiftliği"
    
    def __init__(self, ad, yem_turu, kapasite, mevcut):
        self.ad = ad
        self.yem_turu = yem_turu
        self.kapasite = kapasite
        self.mevcut = mevcut
    
    def durum(self):
        return f"{self.ad} deposunda {self.mevcut} kg {self.yem_turu} var (kapasite {self.kapasite} kg)"
    
    def bos_yer(self):
        return self.kapasite - self.mevcut
    
    def yem_ekle(self, miktar):
        if miktar <= self.bos_yer():
            self.mevcut += miktar
            print(f"{miktar} kg eklendi, boş yer: {self.bos_yer()} kg")
        else:
            print(f"Yer yetmiyor, en fazla {self.bos_yer()} kg eklenebilir")




silo1 = YemDeposu("Silo 1", "mısır silajı", 5000, 3200)
print(silo1.bos_yer())
silo1.yem_ekle(1000)
silo1.yem_ekle(1000)
print(silo1.mevcut)
silo1.yem_ekle(800)

# Beklenen cikti:
# 1800
# 1000 kg eklendi, boş yer: 800 kg
# Yer yetmiyor, en fazla 800 kg eklenebilir
# 4200
# 800 kg eklendi, boş yer: 0 kg


#%% Soru 3 (#26): varsayilan parametre
# Sinifi yine kopyala, gunluk_yem_ver(hayvan_sayisi, hayvan_basi=25) metodunu ekle.
# Gereken yem = hayvan sayisi x hayvan basi yem.
# Depodaki yem yetiyorsa mevcuttan dussun ve mesaj yazsin;
# yetmiyorsa mevcuda DOKUNMADAN uyari yazsin.


class YemDeposu():
    isletme = "Köy Çiftliği"
    
    def __init__(self, ad, yem_turu, kapasite, mevcut):
        self.ad = ad
        self.yem_turu = yem_turu
        self.kapasite = kapasite
        self.mevcut = mevcut
    
    def durum(self):
        return f"{self.ad} deposunda {self.mevcut} kg {self.yem_turu} var (kapasite {self.kapasite} kg)"
    
    def bos_yer(self):
        return self.kapasite - self.mevcut
    
    def yem_ekle(self, miktar):
        if miktar <= self.kapasite - self.mevcut:
            self.mevcut += miktar
            print(f"{miktar} kg eklendi, boş yer: {self.bos_yer()} kg")
        else:
            print(f"Yer yetmiyor, en fazla {self.bos_yer()} kg eklenebilir")
    
    def gunluk_yem_ver(self, hayvan_sayisi, hayvan_basi=25):
        gereken_yem = hayvan_sayisi * hayvan_basi
        if gereken_yem <= self.mevcut:
            self.mevcut -= gereken_yem
            print(f"{hayvan_sayisi} hayvana {gereken_yem} kg verildi, kalan: {self.mevcut} kg")
        else:
            print(f"Yem yetmiyor: {gereken_yem} kg gerekli, depoda {self.mevcut} kg var")




silo2 = YemDeposu("Silo 2", "mısır silajı", 5000, 1000)
silo2.gunluk_yem_ver(35)
silo2.gunluk_yem_ver(5)
silo2.gunluk_yem_ver(10, 20)

# Beklenen cikti:
# 35 hayvana 875 kg verildi, kalan: 125 kg
# 5 hayvana 125 kg verildi, kalan: 0 kg
# Yem yetmiyor: 200 kg gerekli, depoda 0 kg var


#%% Soru 4: calistirmadan tahmin et
# Once Soru 3 hucresini calistirmis ol. Sonra bu hucreyi CALISTIRMADAN
# her satirin ekrana ne yazacagini asagiya yorum olarak yaz,
# sonra calistirip karsilastir.

silo3 = YemDeposu("Silo 3", "saman", 2000, 500)
silo3.yem_ekle(300)
sonuc = silo3.bos_yer()
print(sonuc)
x = silo3.yem_ekle(100)
print(x)

# Tahminim:
#ilk 2 satırı çalıştırınca normal eklkenir 800 olur kalan yerde 1200
#print sonuc 1200
#x = silo3.yem_ekle(100) te 100 kg eklendi bos yer 1100
#print(x) x te bulunan değer yazdırılıyor ama fonk içinde return le bir şey belirtilmediği için None geliyor 
