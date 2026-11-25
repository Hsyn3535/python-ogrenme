# Hatırlatma: def'te return'ün sağında ne varsa, lambda'da iki noktanın sağına o gelir.
#   def f(x):            lambda x: ...
#       return ...

sutler = [28.5, 31.0, 19.5, 22.0, 14.0, 24.5]   # ineklerin günlük sütü (litre)

#%% Soru 1: Bu def'i lambda'ya çevir ve map ile kullan
def haftalik(x):
    return x * 7

a = list(map(lambda x: x*7, sutler))
print(a)





# lambda'lı halini yaz, sonucu print et
# Beklenen: [199.5, 217.0, 136.5, 154.0, 98.0, 171.5]


#%% Soru 2: Bu def'i lambda'ya çevir ve filter ile kullan
def az_mi(x):
    return x < 20

b = list(filter(lambda x: x<20 , sutler))
print(b)





# lambda'lı halini yaz, sonucu print et
# Beklenen: [19.5, 14.0]


#%% Soru 3: Bu sefer def yok, lambda'yı sıfırdan yaz
kupeler = ["TR35-0157", "TR35-0212", "TR35-0357", "TR35-0402"]
# Sonu "57" ile biten küpeleri filter + lambda ile bul (dünkü SQL'deki LIKE '%57' sorusunun Python hali)
# İpucu: metinlerde startswith'in bir de "sonu şununla mı bitiyor" diyen kardeşi var

c = list(filter(lambda x: x.endswith("57"), kupeler))
print(c)

c = list(filter(lambda x: x[-2:]=="57", kupeler))       #istediğin diğer yol
print(c)

# Beklenen: ['TR35-0157', 'TR35-0357']


#%% Soru 4 (zorlu): map + lambda ile her seansın dakikasını sayı olarak çıkar
seanslar = ["kitap:25", "kod:50", "spor:60", "kod:25", "kitap:15"]
# Lambda'nın sağına tek satırda: ayır, doğru parçayı al, sayıya çevir

d = list(map(lambda x: int(x.split(":")[1]), seanslar))
print(d)

# Beklenen: [25, 50, 60, 25, 15]