# alistirma_dosya.py — #28 (os) + open()/with alıştırması (10.12.2026)
# Hücreleri sırayla çalıştır. En sonda F5 ile baştan çalıştırıp her çıktıyı
# "Beklenen" ile karşılaştır.

#%% VERİ (önce bunu çalıştır)
import os

kayitlar = [
    "08.12.2026;TR-0157;24.5",
    "08.12.2026;TR-0212;31.0",
    "09.12.2026;TR-0157;26.5",
    "09.12.2026;TR-0212;29.5",
    "09.12.2026;TR-0348;18.0",
]
#%% Soru 1 — Neredeyim?
# Çalışma klasörünü yazdır. Sonra "sut.txt" bu klasörde var mı, os.listdir()
# kullanarak kontrol et ve sonucu True/False olarak yazdır.
# Klasör 01-temeller değilse os.chdir ile oraya geç (yoldaki ters bölüye dikkat).
#
# Beklenen (ilk çalıştırmada):
# C:\Users\Administrator\Desktop\python-ogrenme\01-temeller
# False
#
# Not: En sondaki F5'te burada True göreceksin. Nedenini bir yorum satırıyla yaz.

os.chdir(r"C:\Users\Administrator\Desktop\python-ogrenme\01-temeller")
print(os.getcwd())

print("sut.txt" in os.listdir())

#çünkü alttaki sorularda yazılmış olacak

#%% Soru 2 — Dosyaya yaz
# "sut.txt" dosyasını "w" moduyla aç. İlk satıra başlık olarak
# tarih;kupe;litre yaz, altına kayitlar listesindeki her kaydı ayrı bir satır
# olarak yaz. Sonra Soru 1'deki True/False kontrolünü tekrar yap.
# Ardından sut.txt'yi Not Defteri'yle açıp gözünle de bak.
#
# Beklenen konsol çıktısı:
# True
#
# Beklenen dosya içeriği (6 satır):
# tarih;kupe;litre
# 08.12.2026;TR-0157;24.5
# 08.12.2026;TR-0212;31.0
# 09.12.2026;TR-0157;26.5
# 09.12.2026;TR-0212;29.5
# 09.12.2026;TR-0348;18.0


with open("sut.txt", "w", encoding="utf-8") as h:
    h.write("tarih;kupe;litre\n")
    for kayit in kayitlar:
        h.write(f"{kayit}\n")
        


print("sut.txt" in os.listdir())

#%% Soru 3 — Dosyadan oku
# sut_oku(dosya_adi) adında bir fonksiyon yaz:
#  - dosyayı okusun, başlık satırını atlasın,
#  - her satırı (tarih, kupe, litre) şeklinde bir tuple'a çevirsin;
#    litre float olsun, tarih ve kupe metin kalsın,
#  - hepsini bir liste olarak DÖNDÜRSÜN (yazdırmasın),
#  - dosya yoksa program çökmesin: "Dosya bulunamadı: <dosya adı>" YAZSIN
#    ve boş liste döndürsün.

# --- fonksiyonun buraya ---

def sut_oku(dosya_adi):
    try:
        with open(dosya_adi, "r", encoding="utf-8") as h:
            h.readline()
            liste = []
            for satir in h: 
                tarih, kupe, litre = satir.split(";")
                veriler = (tarih, kupe, float(litre))
                liste.append(veriler)
            return liste
    except FileNotFoundError:
        print(f"Dosya bulunamadı: {dosya_adi}")
        return []
    
           
        








# --- testler ---
veri = sut_oku("sut.txt")
print(len(veri))
print(veri[0])
print(veri[-1])
print(sut_oku("yok.txt"))
#
# Beklenen:
# 5
# ('08.12.2026', 'TR-0157', 24.5)
# ('09.12.2026', 'TR-0348', 18.0)
# Dosya bulunamadı: yok.txt
# []


#%% Soru 4 — Yeni kayıt ekle
# kayit_ekle(dosya_adi, tarih, kupe, litre) fonksiyonunu yaz: kaydı dosyanın
# SONUNA eklesin; dosyayı silmesin, başlığı tekrar yazmasın.

# --- fonksiyonun buraya ---

def kayit_ekle(dosya_adi, tarih, kupe, litre):
    with open(dosya_adi, "a", encoding="utf-8") as f:
        f.write(f"{tarih};{kupe};{litre}\n")







# --- testler ---
kayit_ekle("sut.txt", "10.12.2026", "TR-0212", 30.0)
veri = sut_oku("sut.txt")
print(len(veri))
print(veri[-1])
#
# Beklenen:
# 6
# ('10.12.2026', 'TR-0212', 30.0)
#
# Sonra bu hücreyi BİR KEZ DAHA çalıştır. len kaç oldu, neden? Cevabını yorum
# satırı olarak yaz. Dosyayı 6 kayda geri döndürmek için hangi hücreleri hangi
# sırayla çalıştırman gerektiğini de yaz.

#len 7 oldu ikinci soruyu tekrar çalıştırısam yeniden yazılır sonra üstüne eklerim tekrar eğer bunu soruyosan

#%% Soru 5 — Rapor dosyası
# sut_oku ile okuduğun veriden her ineğin kayıt sayısını ve ortalama sütünü
# bir sözlük kullanarak hesapla. "rapor.txt" dosyasına her inek için bir satır
# yaz; ortalama 1 basamağa yuvarlansın. Sonra rapor.txt'yi okuyup satır satır
# yazdır. Satırların arasında boş satır OLMAMALI.
#
# Beklenen (Soru 4'teki kayıt bir kez eklenmişken):
# TR-0157: 2 kayıt, ortalama 25.5 L
# TR-0212: 3 kayıt, ortalama 30.2 L
# TR-0348: 1 kayıt, ortalama 18.0 L
veri = sut_oku("sut.txt")
veriler = {}
for parca in veri:
    tarih, kupe, litre = parca
    if kupe not in veriler:
        veriler[kupe] = []
    veriler[kupe].append(litre)

with open("rapor.txt", "w", encoding="utf-8") as f:
    for kupe_num, litreler in veriler.items():
        kayit_sayisi = len(litreler)
        toplam = sum(litreler)
        ortalama = round(toplam / kayit_sayisi, 1)
        f.write(f"{kupe_num}: {kayit_sayisi} kayıt, ortalama {ortalama} L\n")


with open("rapor.txt", "r", encoding="utf-8") as f:
    for satir in f:
        print(satir.strip())









        
    





