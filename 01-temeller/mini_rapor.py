kayitlar = ["16.11.2026:482.5", "17.11.2026:478.7", "18.11.2026:490.0", "19.11.2026:471.2",
            "20.11.2026:485.3", "21.11.2026:468.9", "22.11.2026:495.1"]
hedef = 480
yem_stok = 900
gunluk_yem = 120
aliskanliklar = ["kitap", "spor", "su", "erken kalk"]
yapildi = [True, True, False, True]
cuzdan = 100

#%%A
toplam = 0
tutan_gun = 0
en_yuksek = 0
en_yuksek_gun = 0
for satirlar in kayitlar:
    if float(satirlar[-5:]) >= en_yuksek:
        en_yuksek = float(satirlar[-5:])        #bu if döngüsüne özel neyi nereye eşitlediğimizi tam hatırlayamadım baktım 
        en_yuksek_gun = satirlar[:5]
    if float(satirlar[-5:]) >= hedef:
        tutan_gun += 1
        print(f"{satirlar[:5]}: {satirlar[-5:]} litre (hedef tuttu)")
    else:
        eksik = round(hedef - (float(satirlar[-5:])),1)
        print(f"{satirlar[:5]}: {satirlar[-5:]} litre (hedefin {eksik} altında)")
    toplam += float(satirlar[-5:])
ortalama = round(toplam / len(kayitlar),1)
print(f"En yüksek: {en_yuksek_gun}, {en_yuksek} litre")
print(f"Toplam {round(toplam,1)} litre, ortalama: {ortalama} litre")
print(f"{len(kayitlar)} günün {len(kayitlar) - tutan_gun} gününde hedef tutmadı ")

#%%B
kacan_gunler = 0
for satirlar in kayitlar:
    if float(satirlar[-5:]) < hedef:
        kacan_gunler += 1
        print(f"ilk hedef altı gün {satirlar[:5]}")
        break
if kacan_gunler == 0:
    print("Bu hafta hedef hiç kaçmadı")
#burada zorlandım else i kullanamadım

#%%C
yetecek_gun = 0
while yem_stok >= gunluk_yem:
    yem_stok -= gunluk_yem
    yetecek_gun += 1
print(f"yem {yetecek_gun} gün yeter {yem_stok} kg artar")
#bu soruda bakmadım hiç

#%%D
yapilan_aliskanlik = 0
for aliskanlik, yapilan in zip(aliskanliklar,yapildi):
    if yapilan == True:
        cuzdan += 5
        yapilan_aliskanlik += 1
print(f"{yapilan_aliskanlik}/{len(aliskanliklar)} alışkanlık, cüzdan: {cuzdan}.")
# bunda da bakmadım 