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


ucus3 =Ucus('TK223', 'BOD', 'ANT', '40', '250', '250')
print(ucus3.anons_yap())