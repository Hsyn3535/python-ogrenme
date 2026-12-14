import pandas as pd
import os
os.chdir(r"C:\Users\Administrator\Desktop\python-ogrenme\02-pandas")
print(os.getcwd())


#%% Hazırlık
# Bu hücre tabloları baştan okur. sut bir yerde bozulursa önce bunu tekrar çalıştır.
sut = pd.read_csv("sut.txt", sep=";")
inekler = pd.read_csv("inekler.csv", index_col=0)


#%% Soru 1 - loc ile ilk 3 satır
# sut'un ilk 3 satırını, yalnızca tarih ve litre sütunlarıyla, loc kullanarak al.
# Adı ilk3_loc olsun, yazdır.
#
# Beklenen çıktı:
#         tarih  litre
# 0  08.12.2026   24.5
# 1  08.12.2026   31.0
# 2  09.12.2026   26.5


ilk3_loc = sut.loc[:2, ["tarih", "litre"]]
print(ilk3_loc)

#%% Soru 2 - Aynısı iloc ile
# Aynı satırları ve aynı sütunları bu sefer iloc ile al.
# Adı ilk3_iloc olsun, yazdır.

ilk3_iloc = sut.iloc[:3, [0, 2]]
print(ilk3_iloc)

# --- kodun bu çizginin üstüne, test satırı en sonda kalsın ---
print(ilk3_loc.equals(ilk3_iloc))
#
# Beklenen çıktı:
#         tarih  litre
# 0  08.12.2026   24.5
# 1  08.12.2026   31.0
# 2  09.12.2026   26.5
# True


#%% Soru 3 - Küpe numarası mı, sıra mı?
# inekler tablosunda satır etiketleri küpe numaraları.
# a) TR-0348'in ırkını tek değer olarak al (adı irk_0348) ve yazdır.
# b) Tablodaki ilk iki ineği bütün sütunlarıyla al (adı ilk_iki) ve yazdır.
# İkisinde de önce düşün: soru sıradan mı bahsediyor, etiketten mi?
#
# Beklenen çıktı:
# Holstein
#               irk  dogum_yili
# TR-0157  Holstein        2019
# TR-0212  Simental        2020

irk_0348 = inekler.loc["TR-0348", "irk"]
print(irk_0348)

ilk_iki = inekler.iloc[:2]
print(ilk_iki)


#%% Soru 4 - Süzülmüş tablodan değer almak
# sut'tan yalnızca TR-0157'nin kayıtlarını al (adı s0157) ve yazdır.
# Sonra bu ineğin EN SON ölçümündeki litreyi tek sayı olarak al
# (adı son_litre) ve yazdır.
#
# Beklenen çıktı:
#         tarih     kupe  litre
# 0  08.12.2026  TR-0157   24.5
# 2  09.12.2026  TR-0157   26.5
# 26.5

s0157 = sut.loc[sut.kupe == "TR-0157"]
print(s0157)

son_litre = s0157.litre.iloc[-1]
print(son_litre)

#%% Soru 5 - Ve, veya, parantez
# 09.12.2026 VEYA 10.12.2026 tarihli olup litresi 25'ten fazla olan kayıtları al.
# Adı secilen olsun, yazdır.
# Bu soruda isin kullanma; tarihleri | ile bağla.
#
# Beklenen çıktı:
#         tarih     kupe  litre
# 2  09.12.2026  TR-0157   26.5
# 3  09.12.2026  TR-0212   29.5
# 5  10.12.2026  TR-0212   30.0

secilen = sut.loc[((sut.tarih == "09.12.2026") | (sut.tarih == "10.12.2026")) & (sut.litre > 25)]
print(secilen)


#%% Soru 6 - Sütun eklemek
# sut'a iki sütun ekle:
#   olcum_no: 1'den başlayıp sırayla artan ölçüm numarası
#   kaynak:   her satırda "kova"
# Sonra sut'u yazdır.
#
# Beklenen çıktı:
#         tarih     kupe  litre  olcum_no kaynak
# 0  08.12.2026  TR-0157   24.5         1   kova
# 1  08.12.2026  TR-0212   31.0         2   kova
# 2  09.12.2026  TR-0157   26.5         3   kova
# 3  09.12.2026  TR-0212   29.5         4   kova
# 4  09.12.2026  TR-0348   18.0         5   kova
# 5  10.12.2026  TR-0212   30.0         6   kova

sut["olcum_no"] = range(1, len(sut)+1)
sut["kaynak"] = "kova"
print(sut)
#%% Soru 7 - Çalıştırmadan tahmin et
# Biri litresi 30 olan kayıtları almak isterken şu satırı yazmış:
#
#     yuksekler = sut.litre = 30
#
# ÖNCE tahminini aşağıya yorum olarak yaz:
# Tahmin a) yuksekler ne olur?
# yuksekler litrenin 30 olduğu değişken olarak tanımlanır bence
# Tahmin b) sut'a ne olur?
# bence sütteki tüm litre sütunu 30 olarak değişir 
# SONRA satırı hücreye yazıp çalıştır; yuksekler'i ve sut'u yazdırıp tahminini kontrol et.
# EN SON sut'u düzelt (nasıl düzeltileceğini biliyorsun), satırın doğru halini yaz
# ve yuksekler'i yazdır.
#
# Beklenen çıktı (yalnızca düzeltilmiş hali):
#         tarih     kupe  litre
# 5  10.12.2026  TR-0212   30.0

# yuksekler = sut.litre = 30
# print(yuksekler)

# düzeltme
sut = pd.read_csv("sut.txt", sep=";")
inekler = pd.read_csv("inekler.csv", index_col=0)

yuksekler = sut.loc[(sut.litre == 30)]
print(yuksekler)
