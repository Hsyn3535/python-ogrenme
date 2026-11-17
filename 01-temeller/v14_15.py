#%% v14
x = 0 
while x < 10:
    print(f"{x} degeri 10'dan kucuktur")
    x += 1

x = 0 
while x < 10:
    print(f"{x} degeri 10'dan kucuktur")
    x += 1
else:
    print(f"{x} degeri 10'dan kucuk degildir")

sayi = 5 
toplam = 1 
while sayi > 0:
    toplam *= sayi
    sayi -= 1
print(toplam)

#%% v15
range(10)

list(range(10))

[*range(10)]

for sayi in range(10):
    if sayi > 5:
        print(sayi)

harfler = ["a","b","c"]
for harf in enumerate(harfler):
    print(harf)

for index, harf in enumerate(harfler):
    print(f"{index+1}. harf: {harf}")

ulkeler = ["TR","FR","DE"]
siralamalar = range(1,4)

for ulke in zip(ulkeler,siralamalar):
    print(ulke)
#%%alistirma 0
x = 3
while x > 0:
    print(x)
    x -= 1
print("bitti:",x)
#3 2 1 bitti: 0 

for i in range(1,4):
    print(i)
print("son:",i)
#1 2 3 son: 3

#%% alistirma 1 
yem_stok = 360 
gunluk_yem = 120
yenen_yem_miktari = 0
gun = 0
while yem_stok >= gunluk_yem:
    yem_stok -= gunluk_yem
    gun += 1
    print(f"{gun}. sonunda {yem_stok} kg kaldı")
else:
    print(f"yem {gun} gun yetti {yem_stok} kg arttı")
#%% alistirma 2
secilen = 30
kalan = secilen
while kalan > 0:
    if kalan <= 10:
        print(f"son {kalan} dk, dayan!")
    else:
        print(f"Kalan: {kalan} dk")
    kalan -= 5
print(f"Seans bitti! +{secilen} para")
#%% alistirma 3
sut_listesi = [470.0, 480.0, 490.0, 500.0, 510.0]
en_yuksek_sut = 0
hangi_gun = 1
for gun, sut in enumerate(sut_listesi):
    print(f"{gun + 1}. gun {sut} litre")
    if sut >= en_yuksek_sut:
        en_yuksek_sut = sut
        hangi_gun = gun + 1
print(f"En yüksek {hangi_gun}.gün {en_yuksek_sut} litre")
#%% alistirma 4 
aliskanliklar = ["kitap", "spor", "su", "erken kalk"]
yapildi = [True, False, True, True]
cuzdan = 100
sayac = 0
for aliskanlik,yapildi_mi in zip(aliskanliklar,yapildi):
    if yapildi_mi == True:
        cuzdan += 5
        sayac += 1
        print(f"+ {aliskanlik} +5 para")
    else:
        print(f"- {aliskanlik} yapılmadı")
print(f"{sayac}/{len(aliskanliklar)} alışkanlık yapıldı, cüzdan: {cuzdan}")
