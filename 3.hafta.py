# def selamlama():
#     print("Merhaba")
# selamlama()

# def selamlama(name):
#     print("Merhaba " + name)

# selamlama("Ayhan Bey")



# def yas_hesapla(dogum_yili):
#     return 2023 - dogum_yili

# age_Cinar = yas_hesapla(2017)
# age_Ada = yas_hesapla(2010)
# age_Sena = yas_hesapla(1999)

# print(age_Cinar, age_Ada, age_Sena)




# from datetime import datetime

# def yas_hesapla(dogumYili):
#     return datetime.now().year - dogumYili

# def EmekliligeKacYilKaldi(dogumYili, isim):
#     yas = yas_hesapla(dogumYili)
#     emeklilik = 65 - yas
#     if emeklilik > 0:
#         print(f'{isim} emekliliğinize {emeklilik} yıl kaldı')
#     else:
#         print(f'{isim} Zaten emekli oldunuz')

# EmekliligeKacYilKaldi(1983, 'Ali')
# EmekliligeKacYilKaldi(1950, 'Ahmet')
# EmekliligeKacYilKaldi(1974, 'Yağmur')


# def faktoriyel(x):
#     if x == 0:
#         return 1
#     else:
#         return x * faktoriyel(x-1)


# def fibonacci(n):
#     if n <= 2:
#         return 1
#     else:
#         return fibonacci(n-1) + fibonacci(n-2)


# Python Fonksiyon Alıştırmaları

#     Verilen bir kelimeyi belirtilen kez ekrana yazdıran Python fonksiyonu yazınız.

# def yazdir(kelime, kez):
#     print(kelime * kez)

# yazdir("Merhaba ", 11)


#     Verilen 2 sayı arasındaki tüm asal sayıları bulan Python fonksiyonunu yazınız.

# def asal_sayilari_bul(baslangic, bitis):
#     asal_liste = []                        # asal sayıları burada toplayacağım
#     for sayi in range(baslangic, bitis + 1):
#         if sayi < 2:                       # 0 ve 1 asal değil
#             continue
#         asal_mi = True                     # önce asal olduğunu varsay
#         for i in range(2, sayi):           # 2'den sayıya kadar dene
#             if sayi % i == 0:              # tam bölünüyorsa
#                 asal_mi = False            # asal değil
#                 break                      # boşuna devam etme
#         if asal_mi:                        # hâlâ asalsa
#             asal_liste.append(sayi)        # listeye ekle
#     return asal_liste
# print(asal_sayilari_bul(10, 50))


#     Saati saniyeye çeviren bir fonksiyon yazınız.

# def saat_to_saniye(saat, dakika, saniye):
#     toplam = saat * 3600 + dakika * 60 + saniye
#     return toplam


# sonuc = saat_to_saniye(2, 00, 00)
# print(sonuc)


#     Matematik, Fizik ve Kimya derslerinin Vize ve Final ortalamalarına göre (Vize'nin %40'ı, Final'in %60'ı) öğrencinin derslerden hangi not ile geçtiğini veya kaldığını gösteren bir program yazınız.


# def not_hesapla(ders, vize, final):
#     ortalama = vize * 0.4 + final * 0.6

#     if ortalama >= 50:
#         print(f"{ders}: Ortalama {ortalama:.1f} - Geçti")
#     else:
#         print(f"{ders}: Ortalama {ortalama:.1f} - Kaldı")


# not_hesapla("Matematik", 60, 70)
# not_hesapla("Fizik", 40, 45)
# not_hesapla("Kimya", 80, 90)

# def karesini_al(x):
#     return x ** 2
# print (karesini_al(5))

# sayilar = [*range(1,6)]
# print (sayilar)

# sayilar = [*range(1,6)]
# for index in range(len(sayilar)):
#     sayilar[index] = karesini_al(sayilar[index])
#     print(sayilar)


# sayilar = [*range(1,6)]
# [*map(karesini_al, sayilar)]

# def cift_sayilari_filtrele(x):
#     if x%2==0:
#         cift_sayilari_filtrele(3)
#         return x  if x%2==0 else None
#     cift_sayilari_filtrele(10)


# sayilar = [*range(1,6)]
# [filter(cift_sayilari_filtrele, sayilar)]
    
# sayilar = [*range(1,6)]
# list(map(lambda sayi: sayi**2, sayilar))

# sayilar = [*range(1,6)]
# [*filter(lambda x: x if x%2==0 else None, sayilar)]
# print(sayilar)


# def toplama(x,y): return x+y

# print(toplama(2, 5))

# toplama = lambda x,y: x+y
# print(toplama(3,7))


# def kare_al(sayi): return sayi **2

# kare_all = lambda sayi: sayi**2

# print(kare_al(5))
# print(kare_all(6))

# def kup_al(sayi): return sayi**3

# result = kup_al(5)
# print(result)

# sayilar = [1,2,3,4,5]
# result = list(map(kup_al,sayilar))
# print(result)

# for result in(map(kup_al,sayilar)):
#     print(result)


# sayilar = [1,2,3,4,5,6,7,8]

# def sayi_kontrol(x):
#     return x % 2 == 0
# kontrol = lambda x: x%2==0


# # print(sayi_kontrol(5))
# # print(sayi_kontrol(6))

# result = list(filter(kontrol, sayilar))
# print(result)

# for result in filter(kontrol, sayilar):
#     print(result)

# Lambda fonksiyonu, 

# double = lambda x: x * 2

# print(double(5))


# def carpma(x):
#     return lambda y: x * y

# ikiyle_carp = carpma(2)
# ucle_carp = carpma(3)
# print(ikiyle_carp(18), ucle_carp(18))

# Alıştırma 1: Verilen bir listedeki sayıların ortalamasını hesaplayan bir lambda ifadesi yazınız.

# liste = [10, 20, 30, 40]
# ortalama = lambda liste: sum(liste) / len(liste)
# print(ortalama(liste))

# Alıştırma 2: Verilen bir liste içindeki tek sayıları filtreleyen bir lambda ifadesi yazın.

# liste = [1, 2, 3, 4, 5, 6, 7, 8, 9]
# tek_sayilar = list(filter(lambda x: x % 2 == 1, liste))

# print(tek_sayilar)

# Alıştırma 3: Verilen bir liste içindeki negatif sayıları filtreleyen bir lambda ifadesi yazın.

# Liste = [-1, 1, -2, 2, -3, 3, -4, 4, -5, 5]
# negatif_sayilar = list(filter(lambda X: X < 0, Liste))
# print(negatif_sayilar)

# Alıştırma 4: Verilen listenin elemanları olan tuple'ları sayılara göre büyükten küçüğe sıralayınız.

# Liste = [(5,"e"), (4,"d"), (3,"a"), (2,"c"), (1,"b")]
# buyukten_kucuge = sorted(Liste, reverse=True)
# print(buyukten_kucuge)

# unsorted_list = [('English', 88), ('Science', 90), ('Maths', 97), ('Social sciences', 82)]
# sorted_list = sorted(unsorted_list, reverse=True)
# print(sorted_list)

# func = lambda x: return x
# print(func(2))

#(lambda x: (x + 3) * 5 / 2) (3)

# from functools import reduce
# numbers = [1, 2, 3]
# reduce(lambda x, y: x + y, numbers)



# numbers = [1, 5, 8, 9, 11, 7]

# def square(num):
#     return num ** 2

# result = list(map(square, numbers))
# print(result)


# Sırasıyla listenin elemanlarının karesi alındı ve çıktıya bastırıldı.

# numbers = [1, 5, 8, 9, 11, 4]
# result = list(map(lambda num: num ** 2, numbers))

# print(result)
#Map Alıştırmalar

#Alıştırma 1: math modülünü kullanarak verilen listenin karekökünü hesaplayan fonksiyon yazınız.

# numbers = [9, 16, 25, 36, 144]
# def squer(num):
#     return num ** 2
# result = list(map(lambda num: num ** 2, numbers))
# print(result)

# Alıştırma 2: Verilen listedeki elemanların tek mi çift mi olduklarını liste olarak yazdırınız. (map ve lambda kullanınız.)

# Örnek input:

# numbers = [1, 2, 3, 4, 5]
# numbers = list(filter(lambda x: x % 2 == 1, numbers))

# print(numbers)

# numbers = [1, 2, 3, 4, 5]
# numbers = list(map(lambda x: x % 2 == 1, numbers))

# print(numbers)

# Burada istenilen listedeki elemanlardan hangileri 2'ye kalansız bölünür, yani modu 0 olur.

# numbers = [1, 3, 5, 9, 10, 4]
# result = list(filter(lambda num: num % 2 == 0, numbers))

# print(result)

# def karesini_al(x):
#     return x**2
# # print(karesini_al(5))

#     sayilar = [*range(1,6)]
# # print(sayilar)
# # for index in range(len(sayilar)):
#  sayilar[index] = karesini_al(sayilar[index])
# #     print(sayilar)


# sayilar = [*range(1,6)]
# [map(karesini_al, sayilar)]
# print(sayilar)

# def cift_sayilari_filtrele (x):
#     if x % 2 == 0:
#         print(cift_sayilari_filtrele(4))

# def cift_sayilari_filtrele(x):
#     if x % 2 == 0:
#         return True
#     return False

# print(cift_sayilari_filtrele(4))   # True


# Gecen haftanin tekrari (29 kasim-6 aralik)

# print("Python so easy")

# variable casting - get teh type - case sensetive
# x=7
# y="python"

# print(type(x))
# print(type(y))
# z= 'awsome'
# print(z)


# x=str(7)
# y=int(7)
# z=float(7)

# print (x)
# print(y)
# print(z)


# name=7
# naMe="python"

# print(name)
# print(naMe) 

#variable

# _name="Fehmi"
# name2="Murat"
# my_name="Ayhan"


# print(_name)
# print(name2)
# print(my_name)

# Camel Case - Pascal Case - Snake Case

# x,y,z="Banana","Appel","Grape"

# print(x)
# print(y)
# print(z)

# a=b=c="red"
# print(a)
# print(b)
# print(c)

# Varieble unpacking

# colors=["white","black","blue","red","yellow" ]
# x,y,z,a,b=colors

# print(x)
# print(y)
# print(z)
# print(a)
# print(b)

