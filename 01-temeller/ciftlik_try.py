#%% Soru 1 - guvenli_float
# guvenli_float(metin) fonksiyonunu yaz: metni float'a çevirip döndürsün.
# Çevrilemiyorsa hata vermesin, None döndürsün. (try/except ValueError)
#plan:fonk ismini ve parametresini yaz float olup olmadığını dene floatsa returnle ver değilse except ile returnle

def guvenli_float(metin):
    try:
        return float(metin)
    except ValueError:
        return

print(guvenli_float("22.5"))   # 22.5
print(guvenli_float("-3"))     # -3.0
print(guvenli_float("abc"))    # None
print(guvenli_float("22,5"))   # None   (Türkçe virgül! gerçek tablolarda çok çıkar)
print(guvenli_float(""))       # None


#%% Soru 2 - zaman_verisi_al (v24 Soru 6'nın sağlam hali)
# Kullanıcıdan sağım başlangıç saatini al.
# - Saat sorusu: "Saati giriniz: "
#   tam sayı değilse -> "Lütfen tam sayı girin" yazıp tekrar sor
#   0-23 dışındaysa  -> "Saat 0-23 arası olmalı" yazıp tekrar sor
# - Dakika sorusu: "Dakikayı giriniz: "
#   tam sayı değilse -> "Lütfen tam sayı girin" yazıp tekrar sor
#   0-59 dışındaysa  -> "Dakika 0-59 arası olmalı" yazıp tekrar sor
# - Geçerli olunca "saat: 14, dakika: 30" biçiminde metin döndür.
# İpucu: int() ile çevirmeyi try içine koy.
#plan:fonk adını yaz while true ile sonsuz döngü başlat saati al saatin int oldugunu dene değilse except ile mesajı ver continue ile başa döndur sonra aralığı if ile kjontrol et aralıktaysa else ile breakle bunların aynısını dakikaayda yap

def zaman_verisi_al():
    while True:
        saat = input("Saati giriniz: ")
        try:
            saat = int(saat)
        except ValueError:
            print("Lütfen tam sayı girin")
            continue
        if saat not in range(0,24):
            print("Saat 0-23 arası olmalı")
        else:
            break
    while True:
        dakika = input("Dakikayı giriniz: ")
        try:
            dakika = int(dakika)
        except ValueError:
            print("Lütfen tam sayı girin")
            continue
        if dakika not in range(0,60):
            print("Dakika 0-59 arası olmalı")
        else:
            break
    return f"saat: {saat}, dakika: {dakika}"

print(zaman_verisi_al())


#%% Soru 3 - olcum_satiri_coz
# Hayvan verisi tablosundan gelen bir satırı çöz: "tarih;kupe;sabah_kg;aksam_kg"
# olcum_satiri_coz(satir):
# - Her şey yolundaysa (kupe, round(sabah + aksam, 2)) döndürsün.
# - Sabah ya da akşam sayı değilse "Sayı hatası: <satır>" yazsın, None döndürsün.
# - Satırda eksik parça varsa "Eksik bilgi: <satır>" yazsın, None döndürsün.
# Önemli: eksik parçada HANGİ hata türü çıkıyor? Önce try olmadan deneyip
# hata mesajını oku, sonra except'i ona göre yaz.
#plan: fonk adını yaz parametreyi koy split ile parcala try ile parçaların varlıgını ve sayı olup olm dene except le hataları koyup yazdır en son isteneni returnle


def olcum_satiri_coz(satir):
    parca = satir.split(";")
    try:
        aksam_kg = parca[3]
        sabah_kg = parca[2]
        aksam_kg = float(aksam_kg)
        sabah_kg = float(sabah_kg)
    except ValueError:
        print(f"Sayı hatası: {satir}")
        return
    except IndexError:
        print(f"Eksik bilgi: {satir}")
        return
    return (parca[1], round(sabah_kg + aksam_kg,2))

print(olcum_satiri_coz("04.12.2026;TR-1001;12.5;11"))

print(olcum_satiri_coz("04.12.2026;TR-1002;9,5;8"))

print(olcum_satiri_coz("04.12.2026;TR-1003;14"))


#%% Soru 4 - gunluk_rapor
# gunluk_rapor(satirlar): her satırı Soru 3'teki fonksiyonla çöz.
# Geçerli ve hatalı satırları say, geçerlilerin sütünü topla, sonucu ekrana yazdır.
# Bu fonksiyon ekrana yazar, bir şey döndürmez; o yüzden çağırırken print içine alma.
#plan:fonk ve parametresini koy hesaplanması gereken değşkenleri yaz for ile her satira bak kullanacağın diğer fonksiyonu bir ddeğere ata  if ile koşulları kontrol et printle yazdır 

satirlar = [
    "04.12.2026;TR-1001;12.5;11",
    "04.12.2026;TR-1002;9,5;8",
    "04.12.2026;TR-1003;14",
    "04.12.2026;TR-1004;10.25;9.5",
]


def gunluk_rapor(satirlar):
    gecerli_satir = 0
    hatali_satir = 0
    sut = 0
    for x in satirlar:
        parcalar = olcum_satiri_coz(x)
        if parcalar is None:
            hatali_satir += 1
        else:
            gecerli_satir += 1
            sut += parcalar[1]
    print(f"Geçerli satır: {gecerli_satir}\nHatalı satır: {hatali_satir}\nToplam süt: {round(sut,2)} kg")
 

gunluk_rapor(satirlar)
