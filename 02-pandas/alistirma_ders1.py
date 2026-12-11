import pandas as pd
import os
os.chdir(r"C:\Users\Administrator\Desktop\python-ogrenme\02-pandas")
print(os.getcwd())


#%% Soru 1 - Elle DataFrame
# Üç inek için bir tablo kur, adı inekler olsun.
# Sütunlar: irk, dogum_yili. Satır etiketleri (index) küpe numaraları olsun.
#   TR-0157: Holstein, 2019
#   TR-0212: Simental, 2020
#   TR-0348: Holstein, 2022
# (Irk ve yıllar örnek veri.)
# Tabloyu ve boyutunu yazdır.
#
# Beklenen çıktı:
#               irk  dogum_yili
# TR-0157  Holstein        2019
# TR-0212  Simental        2020
# TR-0348  Holstein        2022
# (3, 2)

inekler = pd.DataFrame({"irk": ["Holstein", "Simental", "Holstein"], "dogum_yili":[2019, 2020, 2022]}, index=["TR-0157", "TR-0212", "TR-0348"])
print(inekler)
print(inekler.shape)





#%% Soru 2 - Series
# TR-0212'nin üç günlük sütünü bir Series olarak kur, adı sut_0212 olsun.
#   Değerler: 31.0, 29.5, 30.0
#   Index: 08.12.2026, 09.12.2026, 10.12.2026
# En alt satırda görünen adı "TR-0212" olsun. Yazdır.
#
# Beklenen çıktı:
# 08.12.2026    31.0
# 09.12.2026    29.5
# 10.12.2026    30.0
# Name: TR-0212, dtype: float64

sut_0212 = pd.Series([31, 29.5, 30], index = ["08.12.2026", "09.12.2026", "10.12.2026"], name="TR-0212")
print(sut_0212)





#%% Soru 3 - sut.txt'yi oku
# sut.txt'yi doğru ayırıcıyla oku, adı sut olsun.
# Boyutunu ve yalnızca ilk 3 satırını yazdır.
#
# Beklenen çıktı:
# (6, 3)
#         tarih     kupe  litre
# 0  08.12.2026  TR-0157   24.5
# 1  08.12.2026  TR-0212   31.0
# 2  09.12.2026  TR-0157   26.5


sut = pd.read_csv("sut.txt", sep=";")
print(sut.shape)
print(sut.head(3))


#%% Soru 4 - Kaydet ve geri oku
# a) Soru 1'deki inekler tablosunu inekler.csv olarak kaydet.
# b) Dosyanın ham halini dünkü open/with ile satır satır yazdır (pandas kullanmadan).
# c) inekler.csv'yi hiç ek parametre vermeden geri oku (adı geri) ve yazdır.
# d) Bu sefer Kaggle'daki 4. sorunun çözümüyle oku (adı geri2) ve yazdır.
#

inekler.to_csv("inekler.csv")

with open("inekler.csv", "r", encoding="utf-8") as f:
    for satir in f:
        print(satir.strip())

geri = pd.read_csv("inekler.csv")
print(geri)

geri2 = pd.read_csv("inekler.csv", index_col=0)
print(geri2)


# --- kodun bu çizginin üstüne, aşağıdaki test satırı en sonda kalsın ---
print(geri2.equals(inekler))
#
# Beklenen çıktı:
# ,irk,dogum_yili
# TR-0157,Holstein,2019
# TR-0212,Simental,2020
# TR-0348,Holstein,2022
#   Unnamed: 0       irk  dogum_yili
# 0    TR-0157  Holstein        2019
# 1    TR-0212  Simental        2020
# 2    TR-0348  Holstein        2022
#               irk  dogum_yili
# TR-0157  Holstein        2019
# TR-0212  Simental        2020
# TR-0348  Holstein        2022
# True
#%% Soru 5 - Çalıştırmadan tahmin et
# inekler.csv'yi sep=";" vererek okursak tablo kaç satır, kaç sütun olur?
# ÖNCE tahminini ve nedenini aşağıya yorum olarak yaz,
# SONRA kodu yazıp çalıştır ve shape'i yazdır.
# Tahmin: tek satır olur diye düşünüyorum 
# Neden:kod bir ; görene kadar ilk satıra yazmaya devam eder bence
#
#sonuc: satıra değil sütuna yazıyormuş sebebi de satırı \n sütunun sep ile ayrılması 
# (Beklenen çıktıyı burada vermiyorum; tahmin etmen gereken şey o.)
#ilk satır başlık olarak gelmiş o yüzden 3 satır var 

deneme = pd.read_csv("inekler.csv", sep=";")
print(deneme.shape)