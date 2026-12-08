#%% SINIFLAR (her soruda buraya ekle; degistirince ONCE bu hucreyi calistir)

class Hayvan():
    
    def __init__(self, kupe, dogum_yili):
        self.kupe = kupe
        self.dogum_yili = dogum_yili
    
    def yas(self, yil=2026):
        return yil - self.dogum_yili
    
    def __repr__(self):
        return f"Hayvan {self.kupe}"

class Inek(Hayvan):
    tur = "Sığır"
    
    def __init__(self, kupe, dogum_yili, irk):
        Hayvan.__init__(self, kupe, dogum_yili)
        self.irk = irk
        self.sutler = []
        
    
    def __repr__(self):
        return f"İnek {self.kupe} | {self.irk} | {self.yas()} yaşında"
    
    def sut_ekle(self, metin):
        try:
            litre = float(metin)
        except ValueError:
            print(f"Geçersiz kayıt: {metin}")
        else:
            if not (litre > 0 and litre <= 60):
                print(f"Mantıksız miktar: {litre}")
            else:
                self.sutler.append(litre)
                print(f"{litre} L eklendi, kayıt sayısı: {len(self.sutler)}")
            
    def ortalama_sut(self):
        if self.sutler == []:
            return None
        else:
            return round(sum(self.sutler)/len(self.sutler),1)
    
    def rapor(self):
        ort = self.ortalama_sut()
        if ort is None:
            return f"{self.kupe}: henüz kayıt yok"
        else:
            return f"{self.kupe}: {len(self.sutler)} kayıt, ortalama {ort} L"








#%% Soru 1 (#25 + #27): ust sinif
# Hayvan adinda bir sinif yaz.
# - __init__ iki sey alsin: kupe, dogum_yili
# - yas(yil=2026) metodu yil - dogum_yili'yi RETURN etsin.
# - __repr__ asagidaki gibi gorunsun.

h1 = Hayvan("TR35-0157", 2021)
print(h1.yas())
print(h1.yas(2030))
print(h1)

# Beklenen cikti:
# 5
# 9
# Hayvan TR35-0157


#%% Soru 2 (#27): kalitim
# Hayvan'dan tureyen Inek sinifini yaz.
# - Sinif niteligi: tur = "Sığır"
# - __init__ uc sey alsin: kupe, dogum_yili, irk.
#   kupe ve dogum_yili'yi Hayvan'in __init__'i yerlestirsin (videodaki gibi).
#   Ayrica sutler adinda BOS bir liste olustursun. sutler'i parametre olarak ALMA,
#   __init__'in icinde bos liste olarak kur.
# - Inek kendi __repr__'ini yazsin (Hayvan'dakinin yerine bu kullanilir).
#   Icindeki yas rakamini yas() metodunu cagirarak al.

inek1 = Inek("TR35-0157", 2021, "Holstein")
print(inek1.tur)
print(inek1.yas())
print(inek1)
print(inek1.sutler)

# Beklenen cikti:
# Sığır
# 5
# İnek TR35-0157 | Holstein | 5 yaşında
# []


#%% Soru 3 (#26 + try): defterden sut kaydi ekleme
# Inek'e sut_ekle(metin) metodunu ekle. Sut miktari METIN olarak gelir ("24.5" gibi).
# - Metin sayiya cevrilemiyorsa: "Geçersiz kayıt: ..." yazsin, listeye bir sey eklemesin.
# - Sayiya cevriliyor ama 0'dan buyuk ve 60'tan kucuk-esit DEGILSE:
#   "Mantıksız miktar: ..." yazsin, eklemesin.
# - Ikisi de degilse sayiyi sutler listesine eklesin ve asagidaki mesaji yazsin.

inek1 = Inek("TR35-0157", 2021, "Holstein")
inek1.sut_ekle("24.5")
inek1.sut_ekle("yirmi")
inek1.sut_ekle("-3")
inek1.sut_ekle("0")
inek1.sut_ekle("60")
inek1.sut_ekle("60.5")
inek1.sut_ekle("61")
print(inek1.sutler)

# Beklenen cikti:
# 24.5 L eklendi, kayıt sayısı: 1
# Geçersiz kayıt: yirmi
# Mantıksız miktar: -3.0
# Mantıksız miktar: 0.0
# 60.0 L eklendi, kayıt sayısı: 2
# [24.5, 60.0]


#%% Soru 4 (#26): None donduren metot ve metot icinden metot
# Inek'e iki metot ekle:
# - ortalama_sut(): kayitlarin ortalamasini 1 basamaga yuvarlayip RETURN etsin;
#   hic kayit yoksa None RETURN etsin (print etmesin).
# - rapor(): ortalama_sut()'u cagirip asagidaki iki cumleden uygun olani RETURN etsin.

inek2 = Inek("TR35-0203", 2022, "Simental")
print(inek2.ortalama_sut())
print(inek2.rapor())
inek2.sut_ekle("22")
inek2.sut_ekle("23.5")
inek2.sut_ekle("21.8")
print(inek2.ortalama_sut())
print(inek2.rapor())

# Beklenen cikti:
# None
# TR35-0203: henüz kayıt yok
# 22.0 L eklendi, kayıt sayısı: 1
# 23.5 L eklendi, kayıt sayısı: 2
# 21.8 L eklendi, kayıt sayısı: 3
# 22.4
# TR35-0203: 3 kayıt, ortalama 22.4 L


#%% Soru 5: calistirmadan tahmin et
# Soru 1-4 bittikten sonra bu hucreyi CALISTIRMADAN her satirin ekrana
# ne yazacagini asagiya yorum olarak yaz, sonra calistirip karsilastir.

inek_a = Inek("TR35-0301", 2020, "Jersey")
inek_b = Inek("TR35-0302", 2023, "Jersey")
inek_a.sut_ekle("18")
print(len(inek_a.sutler), len(inek_b.sutler))
print([inek_a, inek_b])
x = inek_b.rapor()
print(x)
y = inek_a.sut_ekle("20")
print(y)

# Tahminim:
#18.0 L eklendi, kayıt sayısı: 1
#1, 0
#[İnek TR35-0301 | Jersey | 6 yaşında, İnek TR35-0302 | Jersey | 3 yaşında]
#TR35-0302: henüz kayıt yok
#20.0 L eklendi, kayıt sayısı: 2
#None






