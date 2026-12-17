import os
import pandas as pd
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


# hızlı olması için değişken atayıp print etmiyorum

#Groupwise analysis

# groupby("yil") satırları yıllara göre gruplara ayırır (SQL: GROUP BY yil); arkasından sütun ve işlem seçilir.
# Bu satır SQL'deki SELECT yil, COUNT(*) FROM forest GROUP BY yil ile aynı; sayılar sabahki Soru 3 ile tutuyor.
# forest.yil.value_counts() da aynı sayıları verir; fark sıralamada: groupby yıla göre, value_counts çoktan aza sıralar.
# count() boş (NaN) değerleri saymaz, yani COUNT(sütun) gibidir. COUNT(*) karşılığı size(): forest.groupby("yil").size()
forest.groupby("yil").yil.count()


# Her yılın en kısa seansı. 2023'teki 0, yarıda bırakılan tek seanstan geliyor (Ayar Kaldırıldı, basarili False).
forest.groupby("yil").dakika.min()


# apply her grubu küçük bir tablo olarak lambda'ya gönderir: x o an işlenen yılın satırlarıdır, bütün forest değil.
# x.dakika.iloc[0] grubun ilk satırı; veri tarih sırasıyla geldiği için her yılın ilk seansının süresi.
# count, min, max gibi hazır işi olanlarda apply'a gerek yok; apply hazırı olmayan özel işler içindir.
forest.groupby("yil").apply(lambda x: x.dakika.iloc[0])


# Birden fazla sütunla gruplarken adlar liste içinde verilir: ["yil", "etiket"].
#   groupby("yil", "etiket") yazılırsa ikinci ad level yerine geçer: "level name etiket is not the name of the index".
# Sonuç her yıl-etiket çiftinin en uzun seansı: 30 satır, 6 sütun.
# Kaggle'da country ve province sütunlarda da görünür; pandas 3'te grup sütunları apply'a gönderilmez, sadece indekste kalır.
# Lambda içinde x yerine forest yazılırsa en uzun seans bütün tabloda aranır, grubun içinde bulunamaz: KeyError: 386.
a = forest.groupby(["yil", "etiket"]).apply(lambda x: x.loc[x.dakika.idxmax()])


# agg'e liste verince her fonksiyon için ayrı bir sütun çıkar; sütunun adı fonksiyonun adı olur (len, min, max).
# SQL: SELECT yil, COUNT(*), MIN(dakika), MAX(dakika) FROM forest GROUP BY yil
# len satır sayısıdır (boşlar dahil). 2026'daki 180, şimdiye kadarki en uzun seans: 3 saat.
# Dikkat: tırnaksız min/max Python'un kendi fonksiyonlarıdır; pandas 3.1.1 onları olduğu gibi kullanır. Grubun ilk değeri
#   boşsa (NaN) sonuç NaN çıkar, pandas'ın "min"/"max"'ı ise boşları atlar. Kaggle'daki eski pandas aynı satıra FutureWarning verir.
# Güvenli yazım: agg(["size", "min", "max"]). "size" = COUNT(*) (len gibi, boşlar dahil), "count" = COUNT(sütun) (boşları saymaz).
# Aşağıdaki satır Forest'ta boş değer olmadığı için yine de doğru sonuç veriyor.
forest.groupby("yil").dakika.agg([len, min, max])


#Multi-indexes


# İki sütunla gruplayınca indeks iki katlı olur (MultiIndex): dış kat yil, iç kat etiket. SQL: GROUP BY yil, etiket
# 30 satır = verideki 30 farklı yıl-etiket çifti. Dış kat tekrar yazılmaz, boş görünür; alttaki satırlar o yıla aittir.
b = forest.groupby(["yil", "etiket"]).dakika.agg([len])


# Kaggle'da tip pandas.core.indexes.multi.MultiIndex diye görünür; pandas 3 kısaca pandas.MultiIndex yazıyor, aynı şey.
mi = b.index
type(mi)


# reset_index() indeks katlarını normal sütunlara geri çevirir; SQL grup sütunlarını zaten böyle, sütun olarak döndürür.
# Bu satır b'yi değiştirmez, sadece yeni hâlini gösterir (map/apply gibi). Kalıcı olması için b = b.reset_index() gerekir.
b.reset_index()


#Sorting

# sort_values(by="sütun") SQL'deki ORDER BY'dır; varsayılan küçükten büyüğe (ASC). Sonuç yeni tablo, b değişmez.
# Eşit değerlerin (len 1 olanlar gibi) kendi aralarındaki sırası bir şey ifade etmez.
b = b.reset_index()
b.sort_values(by="len")


# ascending=False SQL'deki DESC. En üstte 2026 Hayvan Bakımı 244 var; sabah Soru 2'de bu etiketin toplamı da 244'tü,
# yani hayvan bakımı seanslarının hepsi 2026'da. Tek sütunla gruplayan SQL sorusunun göstermediği bir bilgi.
b.sort_values(by="len", ascending = False)


# sort_index() indekse göre sıralar. reset_index sonrası indeks yine 0-29, o yüzden tablo groupby'ın ilk sırasına döner.
# groupby anahtarları alfabetik sıralar ama büyük harf küçükten önce gelir: 2026'da "Veri", "java uygulama"dan önce.
b.sort_index()


# Birden fazla sütuna göre sıralama: önce yil, aynı yıl içinde len. SQL: ORDER BY yil, len
# Yön sütun sütun da verilebilir: ascending=[True, False] -> ORDER BY yil, len DESC
b.sort_values(by=["yil", "len"])