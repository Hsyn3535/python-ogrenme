#%%v25
class Ucus():
    havayolu = "THY"
ucus1 = Ucus()
print(ucus1.havayolu)

class Ucus():
    havayolu = "THY"
    
    def __init__(self,kod, kalkis, varis, sure, kapasite, yolcu):
        self.kod = kod
        self.kalkis = kalkis
        self.varis = varis
        self.sure = sure
        self.kapasite = kapasite
        self.yolcu = yolcu

ucus2 = Ucus('TK123', 'IST', 'ANK', '60', '300', '50')

print(ucus2.kod)
print(ucus2.havayolu)




class Ucus():
    havayolu = "THY"
    
    def __init__(self,kod, kalkis, varis, sure, kapasite, yolcu):
        self.kod = kod
        self.kalkis = kalkis
        self.varis = varis
        self.sure = sure
        self.kapasite = kapasite
        self.yolcu = yolcu
    
    def anons_yap(self, ):
        return f"{self.kod} sefer sayili {self.kalkis}-{self.varis} ucusumuz {self.sure} dakika sürecektir"


ucus3 =Ucus('TK223', 'BOD', 'ANT', 40, 250, 250)
print(ucus3.anons_yap())

#%%v26

class Ucus():
    havayolu = "THY"
    
    def __init__(self,kod, kalkis, varis, sure, kapasite, yolcu):
        self.kod = kod
        self.kalkis = kalkis
        self.varis = varis
        self.sure = sure
        self.kapasite = kapasite
        self.yolcu = yolcu
    
    def anons_yap(self, ):
        return f"{self.kod} sefer sayili {self.kalkis}-{self.varis} ucusumuz {self.sure} dakika sürecektir"
    def koltuk_sayisi_guncelle(self):
        return self.kapasite - self.yolcu
    
    def bilet_satis(self, bilet_adedi=1):
        if self.yolcu + bilet_adedi <= self.kapasite:
            self.yolcu += bilet_adedi
            self.koltuk_sayisi_guncelle()
            print(f"{bilet_adedi} adet bilet satilmistir, kalan koltuk sayisi {self.koltuk_sayisi_guncelle()}")
        else:
            print("islem gerçekleştirelemedi")
    
    def bilet_iptal(self, bilet_adedi=1):
        if self.yolcu >= bilet_adedi:
            self.yolcu -= bilet_adedi
            print(f"{bilet_adedi} adet bilet iptal edilmiştir, guncel koltuk sayisi {self.koltuk_sayisi_guncelle()}")
        else:
            print("islem gerçekleştirelemedi")
        



ucus3 =Ucus('TK223', 'BOD', 'ANT', 40, 250, 200)
print(ucus3.koltuk_sayisi_guncelle())

ucus3.bilet_satis(5)

ucus3.bilet_satis(50)

ucus3 =Ucus('TK223', 'BOD', 'ANT', 40, 250, 200)
print(ucus3.koltuk_sayisi_guncelle())

ucus3.bilet_iptal()
ucus3.bilet_iptal(500)


#%%v27
class Ucus():
    havayolu = "THY"
    
    def __init__(self,kod, kalkis, varis, sure, kapasite, yolcu):
        self.kod = kod
        self.kalkis = kalkis
        self.varis = varis
        self.sure = sure
        self.kapasite = kapasite
        self.yolcu = yolcu
    
    def __repr__(self):
        return f"{self.kod} sefer sayili ucus, sistemde oluşturulmuştur"
    
    def anons_yap(self, ):
        return f"{self.kod} sefer sayili {self.kalkis}-{self.varis} ucusumuz {self.sure} dakika sürecektir"
    
    def koltuk_sayisi_guncelle(self):
        return self.kapasite - self.yolcu
    
    def bilet_satis(self, bilet_adedi=1):
        if self.yolcu + bilet_adedi <= self.kapasite:
            self.yolcu += bilet_adedi
            self.koltuk_sayisi_guncelle()
            print(f"{bilet_adedi} adet bilet satilmistir, kalan koltuk sayisi {self.koltuk_sayisi_guncelle()}")
        else:
            print("islem gerçekleştirelemedi")
    
    def bilet_iptal(self, bilet_adedi=1):
        if self.yolcu >= bilet_adedi:
            self.yolcu -= bilet_adedi
            print(f"{bilet_adedi} adet bilet iptal edilmiştir, guncel koltuk sayisi {self.koltuk_sayisi_guncelle()}")
        else:
            print("islem gerçekleştirelemedi")

ucus3 =Ucus('TK223', 'BOD', 'ANT', 40, 250, 200)
ucus3.__dir__()
ucus3 =Ucus('TK223', 'BOD', 'ANT', 40, 250, 200)

print(ucus3)


class Seyahat():
    
    def __init__(self, kalkis, varis):
        self.kalkis = kalkis
        self.varis = varis
    
    def anons(self):
        return f"{self.kalkis}-{self.varis} seyahatine hosgeldiniz"

class Otobus(Seyahat):
    
    def __init__(self, kalkis, varis, mola_duraklari):
        Seyahat.__init__(self, kalkis, varis)
        self.mola_duraklari = mola_duraklari


seyahat1 = Seyahat("ANT", "BOD")
print(seyahat1.anons())

oto1 = Otobus("ANT", "BOD", ["FET","ALAN"])

print(oto1.mola_duraklari)

print(oto1.kalkis)

print(oto1.anons())