#%% Soru 1 - Tahmin et (ÇALIŞTIRMADAN)
# Aşağıdaki kodun 3 çıktısını önce tahmin et, tahminlerini print'lerin yanına
# yorum olarak yaz. Sonra çalıştır ve karşılaştır.

def sut_kontrol(kg):
    try:
       if kg > 10:
           return "yeterli"
       else:
           return "yetersiz"
    except TypeError:
        return "hata"



print(sut_kontrol(15))     # tahminin:yeterli
print(sut_kontrol(5))      # tahminin:hata
print(sut_kontrol("on"))   # tahminin: bir error verir bence ama habgisi bilemedim

# 1b) Fonksiyonu düzelt: 10'dan büyükse "yeterli", değilse "yetersiz",
#     sayı değilse "hata" döndürsün.
# Beklenen:
# yeterli
# yetersiz
# hata


#%% Soru 2 - guvenli_int
# guvenli_int(metin): metni int'e çevirip döndürsün, çevrilemiyorsa None döndürsün.
#plan:fonk ve parametreisini yaz try ile metnin int olup olmadığını dene oluyorsa else de returnle olmuyorsa except le hatayı yaz


def guvenli_int(metin):
    try:
        metin = int(metin)
    except ValueError:
        return 
    else:
        return metin

print(guvenli_int("12"))     # 12
print(guvenli_int("-3"))     # -3
print(guvenli_int("12.5"))   # None   (dikkat: ondalıklı metin int'e çevrilemez)
print(guvenli_int("abc"))    # None
print(guvenli_int(""))       # None


#%% Soru 3 - yas_ortalamasi
# yas_ortalamasi(yaslar): listedeki her yaşı Soru 2'deki fonksiyonla çevir.
# Çevrilemeyenler için "Geçersiz yaş: <değer>" yazsın.
# Sonunda geçerli yaş sayısını ve ortalamasını (round 2) yazsın.
# Ekrana yazar, bir şey döndürmez.
#plan:fonk ve parametresini ver konulması gereken değişkenlerden sonra for döngüsü aç if bir değişkene fonksiyonu cagır if ile none dondurup dondurmediğine bak else le de kalan işlemleri tanımla en son printle ekrana yazdır


def yas_ortalamasi(yaslar):
    gecerli_yas = 0
    yas_toplam = 0
    for yas in yaslar:
        x = guvenli_int(yas)
        if x == None:
            print(f"Geçersiz yaş: {yas}")
        else:
            yas_toplam += x
            gecerli_yas += 1
    print(f"Geçerli: {gecerli_yas}, Ortalama yaş: {round((yas_toplam/gecerli_yas),2)}")



yaslar = ["4", "6", "üç", "5", "7.5"]
yas_ortalamasi(yaslar)
# Beklenen:
# Geçersiz yaş: üç
# Geçersiz yaş: 7.5
# Geçerli: 3, Ortalama yaş: 5.0
yaslar = ["üç", "beş"]
