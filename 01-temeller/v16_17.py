#%% v16
harfler = ["a","b","c","d","e"] * 100
for index, harf in enumerate(harfler):
    if harf == "c":
        print(f"{harf} harfi {index}. indexte")
        break

for sayi in range(1,6):
    if sayi % 2 == 0:
        continue
    print(sayi)

for sayi in range(1,6):
    if sayi % 2 != 0:
        print(sayi)


for sayi in range(1,6):
    if sayi % 2 == 0:
        pass
    else:
        print(sayi)
sayi = 3
if sayi < 5:
    pass
else:
    print("hey")
#pass in if kısmı eklenmeden else kısmının kontolü için kullanımı

#%%quiz 2 
kullanici1 = {
    'ad': 'Ferhat',
    'soyad': 'Ibrik',
    'uzmanlik': ['Front-End']
}
kullanici2 = {
    'ad': 'Gokce',
    'soyad': 'Gün',
    'uzmanlik': ['Tasarim']
}
kullanici3 = {
    'ad': 'Mesut',
    'soyad': 'Gün',
    'uzmanlik': ['Front-End']
}
#1.soru
print(kullanici1["uzmanlik"])
#2.soru
kullanici_listesi = [kullanici1, kullanici2, kullanici3]
for insan in kullanici_listesi:
    if "Front-End" in insan.get("uzmanlik"):
        print(insan.get("ad"))
#3.soru
kullanici3["uzmanlik"].append("yazilim")
print(kullanici_listesi)
#4.soru
for insan in kullanici_listesi:
    if len(insan["uzmanlik"]) > 1:
        print(insan.items())
#5.soru
kullanici_yaslari_listesi = [22, 34, 32]
for kullanicilar, yas in zip(kullanici_listesi,kullanici_yaslari_listesi):
    if yas < 30 :
        print(kullanicilar)
#6.soru
deger = 103
x = deger - 1
while x > 1:
    if deger % x == 0:
        print(f"{deger} sayisi asal degil")
        break
    else:
        x -= 1
else:
    print(f"{deger} sayisi asaldir")