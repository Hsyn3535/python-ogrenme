# ciftlik_input.py - #21-22 çiftlik alıştırması (1 Aralık)
# Kural: hesap yapan fonksiyonda input yok. Tek işi girdi almak olan fonksiyon
# input'u içinde tutabilir, ama sonucu print etmez, RETURN eder.
# Her soruda önce "# plan:" satırını doldur.

#%% Soru 1: kupe_gecerli_mi(kupe)
# Küpe "TR" ile başlıyorsa VE içinde "-" varsa True, yoksa False döndürür.
# İpucu: and iki KOŞULU birleştirir; her koşul kendi başına tam bir soru olmalı.
# plan:define fonk yaz sonra if ve and kullanarak istenilen şeyi sorgula return le dön

def kupe_gecerli_mi(kupe):
    if kupe[:2] == "TR" and "-" in kupe:
        return True
    else:
        return False






# Testler:
print(kupe_gecerli_mi("TR35-0157"))   
print(kupe_gecerli_mi("TR350157"))    
print(kupe_gecerli_mi("35-0157"))     
print(kupe_gecerli_mi("350157"))      


#%% Soru 2: sut_aralikta_mi(litre)
# Bir ineğin günlük sütü 0'dan büyük VE en fazla 60 litreyse True, değilse False.
# plan:def ile fonk oluştur parametreyi koy return ile sorguları döndür

def sut_aralikta_mi(litre):
    return litre > 0 and litre <= 60






# Testler:
print(sut_aralikta_mi(28.5))   #-> True
print(sut_aralikta_mi(0))     # -> False
print(sut_aralikta_mi(60))     #-> True    (sınır)
print(sut_aralikta_mi(75))     #-> False
print(sut_aralikta_mi(-3))     #-> False


#%% Soru 3: gecerli_inek_sayisi_al()
# Kullanıcıya "Kaç inek sağıldı?: " diye sorar. Tam sayı girilene kadar
# "lütfen tam sayı girin" deyip tekrar sorar. Geçerli girdiyi int olarak DÖNDÜRÜR.
# plan:fonk oluştur sagilan inek sayisini al while ile sagilan inek değişkrinin int olup olmadıgına bak değilse printle mesaj ver sayıyı bir daha al donguden cık returnle dogruyu ver 

def gecerli_inek_sayisi_al():
    sagilan_inek = input("Kaç inek sağıldı?: ")
    while not sagilan_inek.isdigit():
        print("lütfen tam sayı girin")
        sagilan_inek = input("Kaç inek sağıldı?: ")
    return int(sagilan_inek)





# Test (Spyder'da sırayla gir: on iki -> 12.5 -> 12):
sayi = gecerli_inek_sayisi_al()
print(sayi + 1)
# Beklenen:
# Kaç inek sağıldı?: on iki
# lütfen tam sayı girin
# Kaç inek sağıldı?: 12.5
# lütfen tam sayı girin
# Kaç inek sağıldı?: 12
# 13


#%% Soru 4: ortalama_sut(toplam_sut, inek_sayisi)
# İnek başına ortalama sütü 2 basamağa yuvarlayıp döndürür.
# inek_sayisi 0 ise "inek sayısı 0 olamaz" döndürür.
# plan:fonksiyonu yaz toplam sutu inek sayısına böl round ile 2 basamağa yuvarla if ile 0 durumunu kontrol et


def ortalama_sut(toplam_sut, inek_sayisi):
    if inek_sayisi == 0:
        return "inek sayısı 0 olamaz"
    ortalama = round((toplam_sut/inek_sayisi),2)
    return ortalama





# Testler:
print(ortalama_sut(412.5, 15))   #-> 27.5
print(ortalama_sut(100, 3))     # -> 33.33
print(ortalama_sut(100, 0))      #-> inek sayısı 0 olamaz


#%% Soru 5: programı birleştir (input YALNIZ burada ve Soru 3'ün içinde)
# Kullanıcıdan bugünkü toplam sütü al, inek sayısını Soru 3'teki fonksiyonla al,
# ortalamayı Soru 4'teki fonksiyonla hesaplayıp yazdır.


bugunun_sutu = float(input("bugunun sutunu giriniz:"))
print(ortalama_sut(bugunun_sutu, gecerli_inek_sayisi_al()))



# Dene 1: 412.5 ve 15  -> 27.5
# Dene 2: 100 ve 0     -> inek sayısı 0 olamaz