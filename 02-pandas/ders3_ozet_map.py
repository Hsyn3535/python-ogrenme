import pandas as pd
import os
os.chdir(r"C:\Users\Administrator\Desktop\python-ogrenme\02-pandas")
print(os.getcwd())
sut = pd.read_csv("sut.txt", sep=";")


#Summary functions
# Özet fonksiyonları veriyi özetleyen hazır metotlardır; tabloyu değiştirmez, sadece sonuç döndürür.
# describe() sütunun tipine göre farklı özet verir:
#   sayısal sütunda (litre): count, mean (ortalama), std (yayılım), min, 25%, 50% (medyan), 75%, max
#   metin sütununda (tarih): count, unique (kaç farklı değer), top (en sık geçen), freq (kaç kez geçtiği)

ozet = sut.litre.describe()
print(ozet)

# Tek bir istatistik lazımsa doğrudan çağrılır: mean, median, min, max, sum...
ort = sut.litre.mean()
print(ort)

# unique(): sütundaki farklı değerleri birer kez listeler (SQL'deki SELECT DISTINCT gibi).
essiz = sut.tarih.unique()
print(essiz)

# value_counts(): her değerin kaç kez geçtiğini sayar, çoktan aza sıralar.
#   SQL karşılığı: SELECT tarih, COUNT(*) FROM sut GROUP BY tarih ORDER BY COUNT(*) DESC
#   sut.kupe.value_counts() -> hangi inek kaç kez ölçülmüş: TR-0212 3, TR-0157 2, TR-0348 1
tekrar_sayisi = sut.tarih.value_counts()
print(tekrar_sayisi)


#Maps
# map matematikteki "eşleme" demek: bir değer kümesindeki her elemanı başka bir değere dönüştürür.
# Series.map(f): f fonksiyonunu sütunun HER değerine tek tek uygular, yeni bir Series döndürür.
# Düz Python'daki map(f, liste) ile aynı fikir; fark: burada metot olarak yazılır ve list() gerekmez.
# Örnek: her ölçümün ortalamadan farkı (eksi: ortalamanın altında, artı: üstünde).

ort_duzenleme = sut.litre.map(lambda p: p - ort)
print(ort_duzenleme)


# apply: map'in tablo hali. axis="columns" verilince fonksiyon HER SATIRA bir kez uygulanır.
# Fonksiyona gelen satir bir Series'tir; satir.litre o satırdaki tek litre değeridir (tek sayı).
# Fonksiyon satırı değiştirip return eder; pandas dönen satırları yeni bir tabloda toplar.
# axis="index" verilirse fonksiyon bu sefer her SÜTUNA uygulanır.
# map de apply da yeni bir sonuç döndürür; sut'un kendisi değişmez.
def duzenleme(satir):
    satir.litre = satir.litre - ort
    return satir

cevirme = sut.apply(duzenleme, axis="columns")
print(cevirme)

ilk_satir = sut.head(1)
print(ilk_satir)

# Daha kısa yol: pandas'ın işlemleri bütün sütun üzerinde çalışır, map yazmaya gerek kalmaz.
# sut.litre - ort, sütunun her değerinden ortalamayı çıkarır; sonuç yukarıdaki map ile aynıdır.
# Bu yol hem kısa hem hızlı; map/apply, hazır işlemlerin yetmediği karmaşık dönüşümler içindir.
ort = sut.litre.mean()
print(sut.litre - ort)

# İki sütun arasında da çalışır: metin sütunları + ile birleşir, satır satır eşleşir.
eslesme = sut.kupe + " - " + sut.tarih
print(eslesme)

