def tam_sayiya_cevir():
    girdi = input("bir ondalik sayi gir:")
    
    #print(f"yuvarlama işleminin sonucu {round(float(girdi))}")
    try:
        girdi = float(girdi)
        print(f"yuvarlama işleminin sonucu {round(girdi)}")
    except:
        print(f"{girdi} girdisi ondalik tipe çevrilemiyor")
    
    
    
tam_sayiya_cevir()
#%%
def tam_sayiya_cevir():
    girdi = input("bir ondalik sayi gir:")
    try:
        girdi = float(girdi)
    except:
        print(f"{girdi} girdisi ondalik tipe çevrilemiyor")
    else:
        print(f"yuvarlama işleminin sonucu {round(girdi)}")
#%%
def tam_sayiya_cevir():
    girdi = input("bir ondalik sayi gir:")
    status = ""
    try:
        girdi = float(girdi)
        print(f"yuvarlama işleminin sonucu {round(girdi)}")
        status = "basarili"
    except:
        print(f"{girdi} girdisi ondalik tipe çevrilemiyor")
        status = "basarisiz"
    finally:
        print(f"tam sayiya vecirme islemi {status} olarak tamamlandı")
tam_sayiya_cevir()
#%%
def tam_sayiya_cevir_dongu():
    while True:
        girdi = input("bir ondalik sayi gir:")
        try:
            girdi = float(girdi)
            print(f"yuvarlama işleminin sonucu {round(girdi)}")
            break
        except:
            print(f"{girdi} girdisi ondalik tipe çevrilemiyor")
            pass
tam_sayiya_cevir_dongu()
#%%
try:
    5 + "a"
except TypeError:
    print("girilen verilerle islem yapilamiyor")
#%%
try:
    5 + "a"
except IndexError:
    print("girilen verilerle islem yapilamiyor")
except:
    print("kod duzgun calismiyor")
#%%
liste = []
try:
    liste[-1]
except IndexError:
    print("indexlemeye calıistiginiz elaman listenin disinda")
except:
    print("kod duzgun calismiyor")
#%%
vatandas = {
    "ad": "Hsyn",
    "tc_no": 123123
}
try:
    vatandas["pass_no"]
except IndexError:
    print("indexlemeye calıistiginiz elaman listenin disinda")
except KeyError:
    print("aranan dictionaryde verilen anahtar degeri mevcut degil")
except:
    print("kod duzgun calismiyor")    