#%%soru 1
#plan her zamanki normal üst alma fonksiyonu parametreleri al işlemi returnle
def ustel_sayi_v1(a,b):
    return a**b

print(ustel_sayi_v1(3,2))

#%%soru 2
#plan: aynısının ** işlemi yerine for döngüsü ile yapımı burada sonuc diye değişkeni 1 tanımlayıp b kadar a ile sonucu çarpacağız
def ustel_sayi_v2(a,b):
    sonuc = 1
    for kuvvet in range(1,b+1):
        sonuc*=a
    return sonuc

print(ustel_sayi_v2(5, 2))

#%%soru3
#plan:fonk u yaz parametresini koy listeyi sortla sirala 2.indexe kadar al
def listedeki_en_buyuk_iki_sayi(liste):
    sirali = sorted(liste, reverse=True)
    return sirali[:2]
print(listedeki_en_buyuk_iki_sayi([1,5,2,3,4]))

#%%soru4
#plan:burası öncekiler gibi bir değişkene liste filter içine fonksiyonu ve nerede uygulanacağını koyup ona eşiltleyerek return et 
def str_filtrele(liste):
    filtre = list(filter(lambda x: type(x)== str, liste))
    return filtre
print(str_filtrele([1,2,3,5,'abc','a',True]))

#%%soru5
#plan:ayni şekilde fonk u ve paramatresini ver bir değişkene list map içine x i 1 milyona bölebiliriz böylece altı sfıır gitmiş olur sonra return

def paradan_alti_sifir_at(liste):
    atilmis = list(map(lambda x: x//1000000, liste))    
    return atilmis
print(paradan_alti_sifir_at([1000000, 90000000, 15000000]))

#%%soru6
#plan:
def zaman_verisi_al():
    saat = input("Saati giriniz:")
    dakika = input("Dakikayı giriniz:")
    return f"saat: {saat}, dakika: {dakika}"

print(zaman_verisi_al())