#%%v18
def bes_bastir():
    """
    bilgi
    """
    print(5)
bes_bastir()

def bes_dondur():
    return 5
bes_dondur()

def sayi_dondur(sayi):
    return sayi
sayi_dondur(10)

def sayi_dondur2(sayi=250):
    return sayi
sayi_dondur2()

def buyuk_sayi_dondur(a,b):
    if a>=b:
        return a 
    elif b>=a:
        return b
buyuk_sayi_dondur(5, 10) 

print(buyuk_sayi_dondur(10, 5))   # 10
print(buyuk_sayi_dondur(5, 10))   # 10
print(buyuk_sayi_dondur(5, 5))    # None çıkmamalı, 5 yeterli
#%%v19
def metin_yazdir(a,b):
    buyuk_sayi = buyuk_sayi_dondur(a, b)
    sablon_metin = f"{buyuk_sayi} daha büyük sayidir" #burada f"" yapısını print dışında kullanmamıştım acaba olur mu dedim oldu gibi duruyor
    print(sablon_metin)
metin_yazdir(5, 10) # burada videodan izlediğim kişide sayı çıkıyor ama burada none geliyor o jupyter kullanıyor ondanmı kaynaklanıyor

def isim_soyisim_ayirma(isim_soyisim):
    isim = isim_soyisim.split()[0]
    soyisim = isim_soyisim.split()[1]
    return isim, soyisim
isim_soyisim_ayirma("huseyin yilmaz")

a,b = isim_soyisim_ayirma("huseyin yilmaz")
print(a)
print(b)

" ".join(["huseyin", "yilmaz"]) #buralarda cıktı gelmeyeceğini biliyorum sadece videoda yazdığı için bende yazıyorum görmek açısından
def isim_soyisim_birlestir(isim, soyisim):
    return " ".join([isim, soyisim])

isim_soyisim_birlestir("hsyn", "ylmz")

def isim_soyisim_birlestir2(*args):
    return " ".join(args)

isim_soyisim_birlestir2("erol","mesut","gun")

def gobek_adi_yazdir(**kwargs):
    if "gobekadi" in kwargs:
        print(kwargs["gobekadi"])
    else:
        print("gobekadi yok")

gobek_adi_yazdir(adi="erol", gobekadi="mesut", soyadi="gun")
gobek_adi_yazdir(adi="hsyn", soyadi="ylmz")