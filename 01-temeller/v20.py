#%% map     # mapte her elemanı tek tek metodd sokup her biri için dönen değerleri içeren yeni bir nesne döner 

def karesini_al(x):
    return x**2

karesini_al(5)

sayilar = [*range(1,6)]             # [*....] liste yapmak içindi
print(sayilar)

for index in range(len(sayilar)):
    sayilar[index] = karesini_al(sayilar[index])
print(sayilar)

sayilar = [*range(1,6)]
[*map(karesini_al, sayilar)]        # çıktı vermesi için liste formunda olmalı

#%% filter      #filter da her elemanı tek tek metoda sokup true içeren yeni bir nesne döner

def cift_sayilari_filtrele(x):
    h = x % 2 == 0
    return h

# def cift_sayilari_filtrele(x):
#     return x if x%2==0 else None  # daha ileri bir yöntem diye bahsedildi

cift_sayilari_filtrele(4)

sayilar = [0, 1, 2, 3, 4]
[*filter(cift_sayilari_filtrele, sayilar)]      # filter da map gibi listeye dönüştürülmeli

#%% lambda      #yol üstünde fonk olauşturmak gibi

sayilar = [*range(1,6)]
a = list(map(lambda x: x**2,sayilar))           #bu örnekte istediğin printli yazım var diğerlerinde hızlı ilerlemesi için yazmadım ama aklımda oldugunu burada belirttim
print(a)

sayilar = [0, 1, 2, 3, 4, 5]
print(list(filter(lambda x: x % 2 == 0, sayilar)))   # [0, 2, 4]