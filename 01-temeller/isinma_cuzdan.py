islemler = ["kazanc:25", "harcama:40", "kazanc:50", "harcama:10", "kazanc:5"]

#%% Soru 1: islem_ayir

def islem_ayir(islem):
    islem_turu, dk = islem.split(":")
    return islem_turu,int(dk)

t, m = islem_ayir("kazanc:25")
print(t, m)

t, m = islem_ayir("harcama:40")
print(t, m)          
print(m + 1)

#%% Soru 2: bakiye

#plan:

def bakiye(islemler, baslangic_parasi):
    para = baslangic_parasi
    for islem in islemler:
        islem_turu, miktar = islem_ayir(islem)
        if islem_turu == "kazanc":
            para += miktar
        else:
            para -= miktar
    return para

print(bakiye(islemler, 0))
print(bakiye(islemler, 100))
print(bakiye([], 20))

#%% Soru 3: alabilir_mi

#plan: if ile bakiye yetiyorsa true döndür yetmiyosa false 

def alabilir_mi(islemler, baslangic_parasi, esya_fiyati):
    sonuc = bakiye(islemler, baslangic_parasi) >= esya_fiyati
    return sonuc

print(alabilir_mi(islemler, 0, 30))
print(alabilir_mi(islemler, 0, 31))
print(alabilir_mi(islemler, 100, 120))
