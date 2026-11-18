kayitlar = ["16.11.2026:482.5", "17.11.2026:478.7", "18.11.2026:490.0", "19.11.2026:471.2",
            "20.11.2026:485.3", "21.11.2026:468.9", "22.11.2026:495.1"]
hedef = 480
yem_stok = 900
gunluk_yem = 120
aliskanliklar = ["kitap", "spor", "su", "erken kalk"]
yapildi = [True, True, False, True]
cuzdan = 100

#%% Soru 1: satir_ayir
def satir_ayir(satir):
    parcalar = satir.split(":")
    tarih = parcalar[0][:5]
    sut = float(parcalar[1])
    return tarih, sut

#def satir_ayir(satir):
#    tarih, sut = satir.split(":")
#    return tarih[:5], float(sut)

t, s = satir_ayir("16.11.2026:482.5")
print(t, s)
t, s = satir_ayir("01.12.2026:1002.5")
print(t, s)

#%% Soru 2: ortalama_hesapla
def ortalama_hesapla(liste):
    toplam = 0
    for satirlar in liste:
        tarih, sut = satir_ayir(satirlar)
        toplam += sut
    ortalama = round(toplam / len(liste),1)
    return ortalama
print(ortalama_hesapla(kayitlar))
print(ortalama_hesapla(["01.12.2026:500.0", "02.12.2026:400.0"]))

#%% Soru 3: en_yuksek_bul
def en_yuksek_bul(liste):
    en_yuksek_sut = 0
    en_yuksek_gun = ""
    for satirlar in liste:
        tarih, sut = satir_ayir(satirlar)
        if sut >= en_yuksek_sut:
            en_yuksek_sut = sut
            en_yuksek_gun = tarih
    return en_yuksek_gun, en_yuksek_sut

g, m = en_yuksek_bul(kayitlar)
print(g, m)

g, m = en_yuksek_bul(["01.12.2026:500.0", "02.12.2026:400.0"])
print(g, m)

#%% Soru 4: ilk_kacan_gun
def ilk_kacan_gun(liste,hedef):
    for satirlar in liste:
        tarih, sut = satir_ayir(satirlar)
        if sut < hedef:
            return tarih
    else:
        return "yok" #burası doğaçlama print yok dediğin için böyle yazdım sanki doğru çıkıyor ama tesadüfi olabilir 
print(ilk_kacan_gun(kayitlar, 480))
print(ilk_kacan_gun(kayitlar, 400))

#%% Soru 5: rapor_yazdir
def rapor_yazdir(liste,hedef):
    print(f"Ortalama: {ortalama_hesapla(liste)} litre")
    gun, miktar = en_yuksek_bul(liste)
    print(f"En yüksek: {gun}, {miktar} litre")
    print(f"İlk hedef altı gün: {ilk_kacan_gun(liste, hedef)}")

rapor_yazdir(kayitlar, 480)
rapor_yazdir(kayitlar, 400)