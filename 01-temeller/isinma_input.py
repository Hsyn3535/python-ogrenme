# isinma_input.py - 28 Kasım input ısınması
# Kural: input HİÇBİR fonksiyonun içinde olmayacak. Fonksiyonlar parametre alır,
# input yalnız son hücrede. Böylece testler klavyeye ihtiyaç duymadan çalışır.

#%% Soru 1: sut_durumu(litre, hedef)
# Litre hedefe eşit ya da üstündeyse "hedef tuttu" döndürür.
# Değilse "hedefin altında: X litre eksik" döndürür (X, 2 basamağa yuvarlanmış).
# plan:sut durumu fonksiyonunu olşutur litre değişkenini hedefle kıyasla eşit veya üstündeyse return hedef tuttu değilse return ....bu aşamada roundla 2 basamağı al 

    
def sut_durumu(litre, hedef):
    if litre >= hedef:
        return "hedef tuttu"
    else:
        eksik = hedef - litre
        return f"hedefin altında: {round(eksik,2)} litre eksik"




# Testler:
print(sut_durumu(28.5, 25))   
print(sut_durumu(25, 25))
print(sut_durumu(19.5, 25))   
print(sut_durumu(24.6, 25))   


#%% Soru 2: ahir_kontrol(ahir)
# Çiftlikte A, B ve C ahırları var. Girilen ahır bunlardan biriyse "geçerli ahır",
# değilse "böyle bir ahır yok" döndürür. Küçük harfle girilse de tanımalı.
# Yeni araç: metin.upper() büyük harfe çevirir  -> "b".upper()      == "B"
#            metin.lower() küçük harfe çevirir  -> "AYLIK".lower()  == "aylik"
# plan: fonksiyonun adını yaz ahır bilgisini al if le kontrol et abc yi else le olmama durumunu yaz # daha pratik yolu var gibi uzun uzun eliften de şuan aklıma gelmedi


def ahir_kontrol(ahir):
    ahir_buyuk = ahir.upper()
    if ahir_buyuk in ["A","B","C"]:
        return "geçerli ahır"
    else:
        return "böyle bir ahır yok"




#Testler:
print(ahir_kontrol("B"))   
print(ahir_kontrol("c"))   
print(ahir_kontrol("D"))   


#%% Soru 3: sut_hesapla(litre, sure)
# sure "haftalik" ise litre * 7, "aylik" ise litre * 30 döndürür;
# başka bir şeyse "uygun olmayan girdi". Büyük/küçük harf fark etmemeli.
# plan: fonksiyon adını yaz parametlreleri koy sure değişkenini sorgula ve litre ile işleme sok 


def sut_hesapla(litre, sure):
    sure_kucuk = sure.lower()
    if sure_kucuk == "haftalik":
        return litre * 7
    elif sure_kucuk == "aylik":
        return litre * 30
    else:
        return "uygun olmayan girdi"





# Testler:
print(sut_hesapla(20, "haftalik"))    
print(sut_hesapla(20, "AYLIK"))       
print(sut_hesapla(22.5, "Haftalik"))  
print(sut_hesapla(20, "yillik"))      


#%% Soru 4: kullanıcıyla çalıştır (input YALNIZ burada)
# Kullanıcıdan bugünkü sütü (sayı olarak) ve süreyi (haftalik/aylik) al,
# Soru 3'teki fonksiyona ver, sonucu yazdır.
# Örnek: 20 ve aylik girilirse -> 600.0

girilen_sut = float(input("Sutu giriniz:"))
girilen_sure = input("Sureyi giriniz:")

print(sut_hesapla(girilen_sut, girilen_sure))




