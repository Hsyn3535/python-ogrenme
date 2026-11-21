seanslar = ["kitap:25", "kod:50", "spor:60", "kod:25", "kitap:15"]
#%% Soru 1: seans_ayir

def seans_ayir(seans):
    ad, dk = seans.split(":")
    return ad,int(dk)

a, d = seans_ayir("kod:50")
print(a, d)
a, d = seans_ayir("kitap:5")
print(a, d)
#%% Soru 2: toplam_dakika

def toplam_dakika(seanslar):
    td = 0
    for seans in seanslar:
        td += seans_ayir(seans)[1]
    return td

print(toplam_dakika(seanslar))
print(toplam_dakika(["kod:10"]))

#%% Soru 3: aktivite_dakika
# aranan adi al 
def aktivite_dakika(seanslar,bu_seans):
    sd = 0
    for seans in seanslar:
        ad, dk = seans_ayir(seans)
        if ad == bu_seans:
            sd += dk
    return sd

print(aktivite_dakika(seanslar, "kod"))
print(aktivite_dakika(seanslar, "kitap"))   
print(aktivite_dakika(seanslar, "yuzme"))