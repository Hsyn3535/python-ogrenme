input("Bir sayi giriniz:")

girdi = input("Bir sayi giriniz:")
type(girdi)

girdi = int(input("Bir sayi giriniz:"))
type(girdi)

def uygulama():
    girdia = int(input("Bir sayi giriniz:"))
    islem = input("Verinin tek mi cift mi oldugunu sorgula:")
    if islem == "cift":
        if girdia%2==0:
            return "evet bu bir cift sayidir"
        else:
            return "hayır bu bir cift sayi değildir"
    elif islem=="tek":
        if girdia%2==1:
            return "evet bu bir tek sayidir"
        else:
            return "hayir bu bir tek sayi değildir" 
    else:
        return "uygun olmayan girdi"

print(uygulama())