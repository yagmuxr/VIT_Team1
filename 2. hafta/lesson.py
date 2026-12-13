# # Cevap 1

# filmler = []

# film1 = input("1. filmi girin: ")
# filmler.append(film1)

# film2 = input("2. filmi girin: ")
# filmler.append(film2)

# film3 = input("3. filmi girin: ")
# filmler.append(film3)

# print("Butun liste:", filmler)
# print("Ilk film:", filmler[0])
# print("Son film:", filmler[-1])
# print("Film sayisi:", len(filmler))

# # Cevap 2

# yas = int(input("Kac yasindasin: "))

# if yas < 18:
#     print("Yetiskin degilsin")
# else:
#     print("Yetiskinsin")

# dogumyili = int(input("Doğum yili: "))
# yasiniz = 2025 - dogumyili
# print("2025'te yasiniz:", yasiniz)


# # Cevap 3

# cumle = input("Bir cümle girin: ")

# kacharfvar = cumle.replace(" ", "")
# kackaraktervar = len(cumle.replace(" ", ""))

# kelimeler = cumle.split()
# kackelimevar = len(kelimeler)

# benzersizkelimeler = set(kelimeler)

# enuzunkelime = ""
# for kelime in kelimeler:
#     if len(kelime) > len(enuzunkelime):
#         enuzunkelime = kelime

# print("Boşluk hariç karakter sayısı:", kackaraktervar)
# print("Kelime sayısı:", kackelimevar)
# print("Benzersiz kelimeler:", benzersizkelimeler)
# print("En uzun kelime:", enuzunkelime)

# # Cevap 4

# urunler = {"elma": 3, "muz": 5, "ekmek": 2, "sut": 4}

# sepet = []
# toplam = 0

# for _ in range(3):
#     urun = input("Urun adi girin (elma, muz, ekmek, sut): ").strip().lower()

#     if urun in urunler:
#         sepet.append(urun)
#         toplam += urunler[urun]
#     else:
#         print(f"Uyarı: '{urun}' stokta yok.")

# if sepet:
#     print("Sepetin:", ", ".join(sepet))
# else:
#     print("Sepetin: boş")

# print(f"Toplam Fiyat: {toplam} TL")


# # Cevap 5

# ogrenciler = {}

# for _ in range(3):
#     isim = input("Ogrenci adı: ")
#     n1 = int(input("1. not: "))
#     n2 = int(input("2. not: "))
#     n3 = int(input("3. not: "))
#     ogrenciler[isim] = [n1, n2, n3]

# eniyiogrenci = ""
# eniyiortalama = 0

# for isim, notlar in ogrenciler.items():
#     ortalama = (notlar[0] + notlar[1] + notlar[2]) / 3
#     print(isim, "ortalaması:", ortalama)

#     if ortalama > eniyiortalama:
#         eniyiortalama = ortalama
#         eniyiogrenci = isim

# print("Okul birincisi")

# # Cevap 6

# kutuphane = {
#     "python101": "Var",
#     "datascience": "Var",
#     "algorithms": "Var"
# }

# odunckitaplar = set()

# while True:
#     print("\n1-Kitap Ekle  2-Odunc Al  3-Iade Et  4-Listele  5-Cikis")
#     secim = input("Secim: ").strip()

#     if secim == "1":
#         kitap = input("Kitabin adi: ").strip().lower()
#         if kitap in kutuphane:
#             print("Kitap rafta.")
#         else:
#             kutuphane[kitap] = "Var"
#             print("Eklendi.")

#     elif secim == "2":
#         kitap = input("Kitabin adi: ").strip().lower()
#         if kitap not in kutuphane:
#             print("Kitap bulunamadi.")
#         elif kutuphane[kitap] == "Odunc alindi":
#             print("Odunc alindi.")
#         else:
#             kutuphane[kitap] = "Odunc alindi"
#             odunckitaplar.add(kitap)
#             print("Odunc alindi.")

#     elif secim == "3":
#         kitap = input("Kitabin adi: ").strip().lower()
#         if kitap not in kutuphane:
#             print("Kitap bulunamadi.")
#         elif kutuphane[kitap] == "Var":
#             print("Kitap rafta.")
#         else:
#             kutuphane[kitap] = "Var"
#             odunckitaplar.discard(kitap)
#             print("Iade edildi.")

#     elif secim == "4":
#         for kitap, durum in kutuphane.items():
#             print(kitap, "-", durum)
#         toplam = len(kutuphane)
#         oduncsayi = len(odunckitaplar)
#         print("Toplam:", toplam, "| Var:", toplam - oduncsayi, "| Odunc:", oduncsayi)

#     elif secim == "5":
#         break

#     else:
#         print("Hatali secim.")

# # HeckerRang 

# # Cevap 1

# if __name__ == '__main__':
#     a = int(input())
#     b = int(input())
#     print(a + b)
#     print(a - b)
#     print(a * b)

# # Cevap 2

# if __name__ == '__main__':
#     n = int(input())
#     arr = map(int, input().split())
#     score = sorted(set(arr))
#     print(score[-2])


# # Cevap 3

# if __name__ == '__main__':
#     n = int(input())
#     for sayi in range(1, n +1):
#         print(sayi,end="")


# # Cevap 4

# if __name__ == '__main__':
#     n = int(input())
#     for sayi in range(1, n +1):
#         print(sayi,end="")


# # Cevap 5

# if __name__ == '__main__':
#     n = int(input())
#     student_marks = {}
#     for _ in range(n):
#         name, *line = input().split()
#         scores = list(map(float, line))
#         student_marks[name] = scores
#     query_name = input()
    
#     notlar = student_marks[query_name]
#     ortalama = sum(notlar) / len(notlar)
#     print(f"{ortalama:.2f}")

#     # Cevap 6

# import math
# import os
# import random
# import re
# import sys


# def rotateLeft(d, arr):

# if __name__ == '__main__':
#     fptr = open(os.environ['OUTPUT_PATH'], 'w')

#     first_multiple_input = input().rstrip().split()

#     n = int(first_multiple_input[0])

#     d = int(first_multiple_input[1])

#     arr = list(map(int, input().rstrip().split()))

#     result = rotateLeft(d, arr)

#     fptr.write(' '.join(map(str, result)))
#     fptr.write('\n')

#     fptr.close()
#     def rotateLeft(d, arr):
        
# # Merhaba hocam, yukaridaki odevi tek basima tabi ki yapamdim. Bunlar benim ilk kodlarim. Ancak mumkun oldugu kadar mantigini anlamaya calistim. Iyi calismalar dilerim.