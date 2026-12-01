def sayi_girdisi_kontrol():
    girdi = input("Bir sayi giriniz:")
    if girdi.isdigit():
        print("tebrikler sayi tipi deger girdiniz")
    else:
        print("bu bir sayi tipi değil")
sayi_girdisi_kontrol()
# derste böyle verildiği için yazdım normalde print yazmıyorduk bu sayfadaki her şey videoya göre ekrana yazdırmaması da dahil

def sayi_girdisi_kontrol_dongu():
    girdi = input("Bir sayi giriniz:")
    while not girdi.isdigit():
        print("bu bir sayi tipi değil")
        girdi = input("Bir sayi giriniz:")
    else:
        print("tebrikler sayi tipi deger girdiniz")
sayi_girdisi_kontrol_dongu()

def eposta_kontrol():
    girdi = input("gecerli bir e posta giriniz:")
    while not ("@"in girdi) and ("." in girdi):
        print("gecerli bir e posta degil")
        girdi = input("gecerli bir e posta giriniz:")
    else:
        print("gecerli e posta girdiniz")
eposta_kontrol()

