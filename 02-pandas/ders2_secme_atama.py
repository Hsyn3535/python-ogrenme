#Native accessors
import pandas as pd
import os
os.chdir(r"C:\Users\Administrator\Desktop\python-ogrenme\02-pandas")
print(os.getcwd())

sut = pd.read_csv("sut.txt", sep=";")

# Sütun almanın iki yolu var: sut.tarih ve sut["tarih"]. İkisi de aynı Series'i verir.
# [] her zaman çalışır; nokta, adında boşluk ya da özel karakter olan sütunda çalışmaz.
# Tek bir değer için bir [] daha eklenir: sut["kupe"][0] -> 'TR-0157'

sut.tarih
#hızlı olması için printle yazdırmıyorum

sut["kupe"]


#Indexing in pandas
# loc ve iloc pandas'ın kendi seçicileri; ileri işlerde bunlar kullanılır.

#Index-based selection
# iloc satırı ve sütunu SIRA NUMARASIYLA seçer (0'dan başlar).
# ":" tek başına "hepsi" demek. Liste [0, 1, 2] ve eksi sayı (-1: sondan) da verilebilir.

#Hem `loc` hem de `iloc` ifadelerinde önce satır, sonra sütun belirtilir. 
#Bu durum, yerel Python'da kullandığımız —önce sütun, sonra satır şeklindeki— yöntemin tam tersidir.
#Bu, satırları getirmenin bir nebze daha kolay, sütunları getirmenin ise bir nebze daha zor olduğu anlamına gelir.

sut.iloc[0]

sut.iloc[:, 0]

sut.iloc[:3, 0]

sut.iloc[1:3, 0]

sut.iloc[[0, 1, 2], 0]

sut.iloc[-1:]

#Label-based selection
# loc ETİKETE göre seçer: satırda index değeri, sütunda sütun adı.
# Sütunları adıyla seçebildiği için çoğu işte daha rahat.

sut.loc[0, "litre"]

sut.loc[:, ["tarih", "litre"]]

# loc ve iloc Arasında Seçim Yapmak
#
# iloc: sıraya göre seçer, bitiş HARİÇ (Python dilimleme kuralı) -> sut.iloc[0:3] 3 satır
# loc:  etikete göre seçer, bitiş DAHİL (metin etiketler için)    -> sut.loc[0:3]  4 satır


#Manipulating the index
# set_index("tarih") tarih sütununu satır etiketi yapar. Yeni bir tablo döndürür, sut değişmez.
# Etiketler tekrar edebilir: o tabloda loc["09.12.2026"] 3 satır getirir.

sut.set_index("tarih")


#Conditional selection
# sut.kupe == "TR-0157" her satır için True/False verir; loc'un içine konunca True olan satırlar gelir.
# & = ve, | = veya. Her koşul ayrı parantezde olmalı; Python'un and/or'u burada hata verir.
# isin([...]): değeri listede olanlar. isnull/notnull: boş (NaN) olanlar/olmayanlar.
# sut'ta boş hücre olmadığı için notnull 6 satırın hepsini getiriyor.

sut.kupe == "TR-0157"

sut.loc[sut.kupe == "TR-0157"]

sut.loc[(sut.kupe == "TR-0157") & (sut.litre < 25)]

sut.loc[(sut.kupe == "TR-0157") | (sut.litre < 25)]

sut.loc[sut.kupe.isin(["TR-0157", "TR-0212"])]

sut.loc[sut.kupe.notnull()]


#Assigning data
# sut["yeni"] = tek değer -> bütün satırlara aynı değer yazılır.
# sut["yeni"] = range(...) gibi bir dizi -> her satıra sırayla bir değer yazılır.
# Değişiklik sadece bellekteki tabloda olur; sut.txt'ye dokunmaz.

sut["ahirda"] = "everyone"
sut["ahirda"]


sut["index_backwards"] = range(len(sut), 0, -1)
sut["index_backwards"]