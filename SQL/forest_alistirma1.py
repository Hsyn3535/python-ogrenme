import os
import pandas as pd
import duckdb
os.chdir(r"C:\Users\Administrator\Desktop\python-ogrenme")


#%% Hazırlık (hazır verildi, sadece çalıştır)
# Veri: Forest dökümü, 31.05.2023 - 11.12.2026, 920 seans.
# Aralık 2026 eksik (döküm 11 Aralık'ta alındı). Gece yarısını geçen seanslar başladığı güne sayılır.
ham = pd.read_csv("Veri/forest.csv")

# Forest tarihleri "Wed May 31 19:20:48 GMT+03:00 2023" biçiminde.
# format= ile pandas'a bu kalıbı tarif ediyoruz: %a gün adı, %b ay adı, %d gün, %H:%M:%S saat,
# %z saat dilimi (+03:00), %Y yıl. tz_localize(None) saat dilimi etiketini atar, Türkiye saati kalır.
bicim = "%a %b %d %H:%M:%S GMT%z %Y"
basla = pd.to_datetime(ham["Start Time"], format=bicim).dt.tz_localize(None)
bitis = pd.to_datetime(ham["End Time"], format=bicim).dt.tz_localize(None)

# SQL'de rahat çalışmak için sade bir tablo kuruyoruz:
forest = pd.DataFrame({
    "tarih": basla.dt.date,       # seansın günü
    "yil": basla.dt.year,
    "ay": basla.dt.month,
    "saat": basla.dt.hour,        # seansın başladığı saat (0-23)
    "etiket": ham["Tag"],
    "agac": ham["Tree Type"],
    "dakika": ((bitis - basla).dt.total_seconds() / 60).round().astype(int),
    "basarili": ham["Is Success"],
})
print(forest.shape)

# Sorgu kalıbı: SQL'i üç tırnaklı bir metne yaz, duckdb'ye ver, sonucu pandas tablosu olarak yazdır.
# DuckDB, Python'daki forest tablosunu adıyla tanır.
sorgu = """
SELECT *
FROM forest
LIMIT 3
"""
print(duckdb.sql(sorgu).df())

# Not: SUM sonuçları 91103.0 gibi .0 ile görünür. DuckDB büyük tam sayıyı pandas'a
# ondalıklı aktarıyor; değer aynı, dert etme.
#
# Beklenen çıktı:
# (920, 8)
#        tarih   yil  ay  saat           etiket           agac  dakika  basarili
# 0 2023-05-31  2023   5    19             Ders  Yıldız Mercan      30      True
# 1 2023-05-31  2023   5    21  Ayar Kaldırıldı    Sedir Ağacı       0     False
# 2 2023-05-31  2023   5    21             Ders    Sedir Ağacı      25      True


#%% Soru 1 - Isınma: üç buçuk yılın toplamı
# Toplam seans sayısını (adı seans) ve toplam dakikayı (adı toplam_dk) bul.
#
# Beklenen çıktı:
#    seans  toplam_dk
# 0    920    91103.0

sorgu1 = """
SELECT COUNT(*) AS seans, SUM(dakika) AS toplam_dk
FROM forest;
"""
print(duckdb.sql(sorgu1).df())



#%% Soru 2 - Zamanım nereye gitti?
# Her etiket için seans sayısını (seans) ve toplam dakikayı (toplam_dk) bul.
# En çok zaman ayrılan etiket en üstte olsun.
#
# Beklenen çıktı:
#                etiket  seans  toplam_dk
# 0                Spor    239    31930.0
# 1       Hayvan Bakımı    244    29858.0
# 2              Ara iş    103    12499.0
# 3                Ders    189     6707.0
# 4   Kariyer Hazırlığı     33     3944.0
# 5             yazılım     26     1657.0
# 6     Ayar Kaldırıldı     30     1455.0
# 7       java uygulama      9     1294.0
# 8               Kitap     18      589.0
# 9            Dinlenme     17      446.0
# 10               oyun      5      431.0
# 11              yemek      6      260.0
# 12               Veri      1       33.0


sorgu2 ="""
SELECT etiket, COUNT(*) AS seans, SUM(dakika) AS toplam_dk
FROM forest
GROUP BY etiket
ORDER BY SUM(dakika) DESC;
"""
print(duckdb.sql(sorgu2).df())




#%% Soru 3 - Yıllar
# Her yıl için seans sayısını (seans) ve toplam dakikayı (toplam_dk) bul, yıl sırasıyla.
#
# Beklenen çıktı:
#     yil  seans  toplam_dk
# 0  2023     54     1708.0
# 1  2024    128     4869.0
# 2  2025    152    13742.0
# 3  2026    586    70784.0


sorgu3="""
SELECT yil, COUNT(*) AS seans, SUM(dakika) AS toplam_dk
FROM forest
GROUP BY yil
ORDER BY yil ASC;
"""
print(duckdb.sql(sorgu3).df())



#%% Soru 4 - HAVING: büyük etiketler
# Toplam süresi 3000 dakikayı geçen etiketleri ve toplam dakikalarını (toplam_dk) bul,
# büyükten küçüğe. (PostgreSQL kuralı: HAVING'de alias yok.)
#
# Beklenen çıktı:
#               etiket  toplam_dk
# 0               Spor    31930.0
# 1      Hayvan Bakımı    29858.0
# 2             Ara iş    12499.0
# 3               Ders     6707.0
# 4  Kariyer Hazırlığı     3944.0


sorgu4="""
SELECT etiket, SUM(dakika) AS toplam_dk
FROM forest
GROUP BY etiket
HAVING SUM(dakika) > 3000
ORDER BY SUM(dakika) DESC;
"""
print(duckdb.sql(sorgu4).df())




#%% Soru 5 - WHERE ve HAVING birlikte: 2026'nın yoğun ayları
# Yalnızca 2026'daki seanslara bak. Her ay için toplam dakikayı (toplam_dk) bul;
# sadece toplamı 6000 dakikayı geçen aylar gelsin, en yoğun ay en üstte.
# Önce düşün: hangi şart satırlara ait, hangisi gruplara?
#
# Beklenen çıktı:
#    ay  toplam_dk
# 0   8    14078.0
# 1  11    11222.0
# 2   9     9220.0
# 3   7     7766.0
# 4  10     6504.0
# 5  12     6436.0

sorgu5="""
SELECT ay, SUM(dakika) AS toplam_dk
FROM forest
WHERE yil = 2026
GROUP BY ay
HAVING SUM(dakika) > 6000
ORDER BY SUM(dakika) DESC;
"""
print(duckdb.sql(sorgu5).df())



#%% Soru 6 - Kaç farklı gün?
# Her yıl Forest'ı kaç FARKLI günde kullanmışım? Adı gun olsun, yıl sırasıyla.
# (Bir günde birden çok seans olabilir.)
#
# Beklenen çıktı:
#     yil  gun
# 0  2023   16
# 1  2024   33
# 2  2025   98
# 3  2026  216

sorgu6="""
SELECT yil, COUNT(DISTINCT tarih) AS gun
FROM forest
GROUP BY yil
ORDER BY yil ASC;
"""
print(duckdb.sql(sorgu6).df())


#%% Soru 7 - Ortalama seans süresi
# En az 30 seansı olan etiketler için seans sayısını (seans) ve ortalama seans süresini
# (ort_dk, 1 ondalık basamağa yuvarlanmış) bul; ortalaması en uzun olan en üstte.
# İpucu: yuvarlama için ROUND(değer, basamak).
#
# Beklenen çıktı:
#               etiket  seans  ort_dk
# 0               Spor    239   133.6
# 1      Hayvan Bakımı    244   122.4
# 2             Ara iş    103   121.3
# 3  Kariyer Hazırlığı     33   119.5
# 4    Ayar Kaldırıldı     30    48.5
# 5               Ders    189    35.5

sorgu7="""
SELECT etiket, COUNT(*) AS seans, ROUND(AVG(dakika),1) AS ort_dk
FROM forest
GROUP BY etiket
HAVING COUNT(*) >= 30
ORDER BY ROUND(AVG(dakika),1) DESC;
"""
print(duckdb.sql(sorgu7).df())

#%% Soru 8 - Kendi sorun
# Bu veriye sormak istediğin bir soruyu Türkçe yaz, sonra SQL'e çevir ve çalıştır.
# Sonuç sana bir şey söylediyse onu da bir yorum satırıyla not et.
# (Beklenen çıktı yok, soru senin.)
# Soru:her yıl bir önceki yılların toplamına göre yüzde kaç artmış(gelişmiş) yıl ve gelişme olarak iki sütun oalcak azalan şekilde bakalım yazabilecekmiyim

sorgu8="""
SELECT yil, SUM(dakika)
FROM forest
GROUP BY yil;
"""
print(duckdb.sql(sorgu8).df())

#LAG (pencere fonksiyonları) öğrenince dönülecek!!!

