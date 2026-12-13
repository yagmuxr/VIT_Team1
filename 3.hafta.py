# 3. hafta odevi (1. takim ile beraber calisildi. Yardim alinarak yapildi.

# 1. Veri Yapilari
movies = {
    "Galaxy Quest 2": {
        "genres": {"Comedy", "Sci-Fi"},
        "showtimes": [
            ("20:00", 10.0, 20),
            ("22:30", 11.5, 12),
        ],
        "tickets_sold": 5,
    }
}

snacks = {
    "Popcorn": 5.0,
    "Cola": 3.0,
    "Water": 2.0,
}

customer_history = {}


2. GORUNTULEME VE ARAMA FONKSIYONLARI
def show_snacks(snacks_menu):
    print("\n--- Snack Bar ---")
    if not snacks_menu:
        print("Snack menusu bos.")
        return
    for item_name, price in snacks_menu.items():
        print(f"{item_name}: ${price:.2f}")


def add_movie(movies_dict, title, genres_set, showtimes_list):
    clean_title = title.strip()
    if not clean_title:
        print("Film adi bos olamaz.")
        return
    if not genres_set or not showtimes_list:
        print("En az bir tur ve bir seans girmelisiniz.")
        return

    movies_dict[clean_title] = {
        "genres": set(genres_set),
        "showtimes": list(showtimes_list),
        "tickets_sold": 0,
    }
    print(f"'{clean_title}' eklendi.")


def find_movies_by_genre(movies_dict, target_genre):
    target_clean = target_genre.strip().lower()
    if not target_clean:
        return []

    matches = []
    for title, movie_info in movies_dict.items():
        genres_clean = {g.lower() for g in movie_info.get("genres", set())}
        if target_clean in genres_clean:
            matches.append(title)
    return matches


def get_available_showtimes(showtimes, needed_tickets=1):
    if needed_tickets <= 0:
        return []
    return list(filter(lambda seat: seat[2] >= needed_tickets, showtimes))


# 3. ISLEVSEL HESAPLAMA VE OZYINELEME
def calculate_snacks_total(snacks_cart, snacks_menu):
    if not snacks_cart:
        return 0.0
    line_totals = list(
        map(lambda item: snacks_menu.get(item[0], 0.0) * item[1], snacks_cart)
    )
    return reduce(lambda acc, total: acc + total, line_totals, 0.0)


def apply_tiered_fees(subtotal, rates):
    if not rates:
        return subtotal
    updated_amount = subtotal + (subtotal * rates[0])
    return apply_tiered_fees(updated_amount, rates[1:])


def calculate_order_total(ticket_price, ticket_count, snacks_cart, snacks_menu):
    if ticket_count < 0:
        ticket_count = 0
    ticket_total = ticket_price * ticket_count
    snacks_total = calculate_snacks_total(snacks_cart, snacks_menu)
    subtotal = ticket_total + snacks_total

    if subtotal <= 0:
        return 0.0
    return apply_tiered_fees(subtotal, [0.05, 0.02, 0.01])


# 4. KOLTUK, SATIS, FIS VE GECMIS
def book_tickets(movies_dict, title, showtime_idx, count):
    movie = movies_dict.get(title)
    if not movie:
        print("Film bulunamadi.")
        return None

    showtimes = movie.get("showtimes", [])
    if showtime_idx < 0 or showtime_idx >= len(showtimes):
        print("Gecersiz seans secimi.")
        return None

    saat, fiyat, bos_koltuk = showtimes[showtime_idx]
    if count <= 0 or count > bos_koltuk:
        print("Gecersiz bilet adedi veya yeterli bos koltuk yok.")
        return None

    updated = (saat, fiyat, bos_koltuk - count)
    showtimes[showtime_idx] = updated
    movie["tickets_sold"] = movie.get("tickets_sold", 0) + count
    return updated


def print_receipt(customer, title, showtime_tuple, ticket_count, snacks_cart, snacks_menu, final_total):
    saat, fiyat, _ = showtime_tuple
    ticket_total = fiyat * ticket_count

    print("\n=== SIPARIS OZETI ===")
    print(f"Musteri : {customer.strip() or 'Misafir'}")
    print(f"Film    : {title} ({saat})")
    print(f"Bilet   : {ticket_count} x ${fiyat:.2f} = ${ticket_total:.2f}")

    for item_name, qty in snacks_cart:
        unit_price = snacks_menu.get(item_name, 0.0)
        print(f"Urun    : {item_name} x {qty} = ${unit_price * qty:.2f}")

    print(f"Genel Toplam (Ucretler Dahil): ${final_total:.2f}")


def record_order(history, customer, title, showtime_str, ticket_count, snacks_cart, final_total):
    name = customer.strip() or "Misafir"
    order_record = (
        title,
        showtime_str,
        ticket_count,
        tuple(snacks_cart),
        round(final_total, 2),
    )
    customer_orders = history.get(name, [])
    customer_orders.append(order_record)
    history[name] = customer_orders


def show_customer_history(history, customer):
    name = customer.strip() or "Misafir"
    orders = history.get(name, [])

    if not orders:
        print(f"'{name}' icin kayitli gecmis siparis bulunamadi.")
        return

    print(f"\n=== {name} - GECMIS SIPARISLER ===")
    for idx, (title, showtime_str, ticket_count, snacks_tuple, total) in enumerate(orders, start=1):
        print(f"{idx}. {title} ({showtime_str}) | Bilet: {ticket_count} | Toplam: ${total:.2f}")
        if snacks_tuple:
            snacks_text = ", ".join(f"{item} x{qty}" for item, qty in snacks_tuple)
            print(f"   Atistirmaliklar: {snacks_text}")


# 5. KONSOL GIRDI VE SIPARIS AKISI
def read_int(prompt):
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Lutfen gecerli bir tam sayi girin.")


def handle_order(movies_dict, snacks_menu, history):
    customer = input("Musteri adi: ").strip() or "Misafir"

    if not movies_dict:
        print("Sistemde kayitli film yok.")
        return

    print("\n--- Filmler ---")
    titles = list(movies_dict.keys())
    for i, t in enumerate(titles):
        print(f"{i}. {t}")

    movie_idx = read_int("Film numarasi secin: ")
    if movie_idx < 0 or movie_idx >= len(titles):
        print("Gecersiz film secimi.")
        return

    chosen_title = titles[movie_idx]
    movie_info = movies_dict.get(chosen_title, {})
    all_showtimes = movie_info.get("showtimes", [])
    available = get_available_showtimes(all_showtimes, needed_tickets=1)

    if not available:
        print("Bu film icin musait seans kalmamis.")
        return

    print("\n--- Seanslar ---")
    for i, (saat, fiyat, bos) in enumerate(all_showtimes):
        print(f"{i}. {saat} | Fiyat: ${fiyat:.2f} | Bos koltuk: {bos}")

    show_idx = read_int("Seans numarasi secin: ")
    ticket_count = read_int("Kac bilet istiyorsunuz: ")

    updated_showtime = book_tickets(movies_dict, chosen_title, show_idx, ticket_count)
    if not updated_showtime:
        return

    snacks_cart = []
    show_snacks(snacks_menu)
    while True:
        snack_name = input("Atistirmalik adi (bitirmek icin Enter): ").strip()
        if not snack_name:
            break
        qty = read_int(f"'{snack_name}' adedi: ")
        if qty > 0:
            snacks_cart.append((snack_name, qty))
        else:
            print("Adet 0'dan buyuk olmali.")

    _, unit_price, _ = updated_showtime
    final_total = calculate_order_total(unit_price, ticket_count, snacks_cart, snacks_menu)

    print_receipt(customer, chosen_title, updated_showtime, ticket_count, snacks_cart, snacks_menu, final_total)
    record_order(history, customer, chosen_title, updated_showtime[0], ticket_count, snacks_cart, final_total)


def run_menu():
    while True:
        print("\n=== SINEMA REZERVASYON SISTEMI ===")
        print("1. Snack menusunu goster")
        print("2. Yeni film ekle")
        print("3. Ture gore film ara")
        print("4. Bilet ve atistirmalik siparisi ver")
        print("5. Musteri gecmisini gor")
        print("0. Cikis")

        choice = input("Seciminiz: ").strip()

        if choice == "1":
            show_snacks(snacks)
        elif choice == "2":
            title = input("Film adi: ")
            genre_raw = input("Turler (virgulle ayirin, ornek Sci-Fi,Drama): ")
            genres_set = {g.strip() for g in genre_raw.split(",") if g.strip()}
            time_str = input("Seans saati (ornek 18:00): ").strip()
            price_raw = input("Bilet fiyati (ornek 11.5): ").strip().replace(",", ".")
            seats = read_int("Bos koltuk sayisi: ")
            try:
                price = float(price_raw)
                add_movie(movies, title, genres_set, [(time_str, price, seats)])
            except ValueError:
                print("Gecersiz fiyat girdiniz.")
        elif choice == "3":
            target = input("Aranan tur: ")
            found = find_movies_by_genre(movies, target)
            print("Bulunan filmler:", found if found else "Eslesen film yok.")
        elif choice == "4":
            handle_order(movies, snacks, customer_history)
        elif choice == "5":
            customer = input("Musteri adi: ")
            show_customer_history(customer_history, customer)
        elif choice == "0":
            print("Cikis yapiliyor. Iyi gunler!")
            break
        else:
            print("Gecersiz secim. Lutfen 0-5 arasinda bir deger girin.")


# 6. UC DURUM TESTLERI VE CALISTIRMA
def run_edge_case_tests():
    # 1. 0 bilet testi
    assert book_tickets(movies, "Galaxy Quest 2", 0, 0) is None

    # 2. Gecersiz seans testi
    assert book_tickets(movies, "Galaxy Quest 2", 99, 1) is None

    # 3. Bos sepet testi
    assert calculate_snacks_total([], snacks) == 0.0

    # 4. Menude olmayan urun testi
    assert calculate_snacks_total([("Nachos", 2)], snacks) == 0.0

    print("Tum uc durum testleri basarili!")


if __name__ == "__main__":
    run_edge_case_tests()
    run_menu()


def tanitim():
    print("Kamil")
    print("Kutahya")

tanitim()
tanitim()


def isarte(n):
    if n<0:
        print("negatif")
    elif n==0:
        print(0)
    else:
        print("Pozitif")

isarte(1)        


def selamlama():
    print("Merhaba")

def selamlama(name):
    print("Merhaba " + name)

selamlama("Ayhan Bey")



def yas_hesapla(dogum_yili):
    return 2023 - dogum_yili

age_Cinar = yas_hesapla(2017)
age_Ada = yas_hesapla(2010)
age_Sena = yas_hesapla(1999)

print(age_Cinar, age_Ada, age_Sena)




from datetime import datetime

def yas_hesapla(dogumYili):
    return datetime.now().year - dogumYili

def EmekliligeKacYilKaldi(dogumYili, isim):
    yas = yas_hesapla(dogumYili)
    emeklilik = 65 - yas
    if emeklilik > 0:
        print(f'{isim} emekliliğinize {emeklilik} yıl kaldı')
    else:
        print(f'{isim} Zaten emekli oldunuz')

EmekliligeKacYilKaldi(1983, 'Ali')
EmekliligeKacYilKaldi(1950, 'Ahmet')
EmekliligeKacYilKaldi(1974, 'Yağmur')


def faktoriyel(x):
    if x == 0:
        return 1
    else:
        return x * faktoriyel(x-1)


def fibonacci(n):
    if n <= 2:
        return 1
    else:
        return fibonacci(n-1) + fibonacci(n-2)


Python Fonksiyon Alıştırmaları

    Verilen bir kelimeyi belirtilen kez ekrana yazdıran Python fonksiyonu yazınız.

def yazdir(kelime, kez):
    print(kelime * kez)

yazdir("Merhaba ", 11)


    Verilen 2 sayı arasındaki tüm asal sayıları bulan Python fonksiyonunu yazınız.

def asal_sayilari_bul(baslangic, bitis):
    asal_liste = []                        # asal sayıları burada toplayacağım
    for sayi in range(baslangic, bitis + 1):
        if sayi < 2:                       # 0 ve 1 asal değil
            continue
        asal_mi = True                     # önce asal olduğunu varsay
        for i in range(2, sayi):           # 2'den sayıya kadar dene
            if sayi % i == 0:              # tam bölünüyorsa
                asal_mi = False            # asal değil
                break                      # boşuna devam etme
        if asal_mi:                        # hâlâ asalsa
            asal_liste.append(sayi)        # listeye ekle
    return asal_liste
print(asal_sayilari_bul(10, 50))


    Saati saniyeye çeviren bir fonksiyon yazınız.

def saat_to_saniye(saat, dakika, saniye):
    toplam = saat * 3600 + dakika * 60 + saniye
    return toplam


sonuc = saat_to_saniye(2, 00, 00)
print(sonuc)


    Matematik, Fizik ve Kimya derslerinin Vize ve Final ortalamalarına göre (Vize'nin %40'ı, Final'in %60'ı) öğrencinin derslerden hangi not ile geçtiğini veya kaldığını gösteren bir program yazınız.


def not_hesapla(ders, vize, final):
    ortalama = vize * 0.4 + final * 0.6

    if ortalama >= 50:
        print(f"{ders}: Ortalama {ortalama:.1f} - Geçti")
    else:
        print(f"{ders}: Ortalama {ortalama:.1f} - Kaldı")


not_hesapla("Matematik", 60, 70)
not_hesapla("Fizik", 40, 45)
not_hesapla("Kimya", 80, 90)

def karesini_al(x):
    return x ** 2
print (karesini_al(5))

sayilar = [*range(1,6)]
print (sayilar)

sayilar = [*range(1,6)]
for index in range(len(sayilar)):
    sayilar[index] = karesini_al(sayilar[index])
    print(sayilar)


sayilar = [*range(1,6)]
[*map(karesini_al, sayilar)]

def cift_sayilari_filtrele(x):
    if x%2==0:
        cift_sayilari_filtrele(3)
        return x  if x%2==0 else None
    cift_sayilari_filtrele(10)


sayilar = [*range(1,6)]
[filter(cift_sayilari_filtrele, sayilar)]
    
sayilar = [*range(1,6)]
list(map(lambda sayi: sayi**2, sayilar))

sayilar = [*range(1,6)]
[*filter(lambda x: x if x%2==0 else None, sayilar)]
print(sayilar)


def toplama(x,y): return x+y

print(toplama(2, 5))

toplama = lambda x,y: x+y
print(toplama(3,7))


def kare_al(sayi): return sayi **2

kare_all = lambda sayi: sayi**2

print(kare_al(5))
print(kare_all(6))

def kup_al(sayi): return sayi**3

result = kup_al(5)
print(result)

sayilar = [1,2,3,4,5]
result = list(map(kup_al,sayilar))
print(result)

for result in(map(kup_al,sayilar)):
    print(result)


sayilar = [1,2,3,4,5,6,7,8]

def sayi_kontrol(x):
    return x % 2 == 0
kontrol = lambda x: x%2==0


# print(sayi_kontrol(5))
# print(sayi_kontrol(6))

result = list(filter(kontrol, sayilar))
print(result)

for result in filter(kontrol, sayilar):
    print(result)

Lambda fonksiyonu, 

double = lambda x: x * 2

print(double(5))


def carpma(x):
    return lambda y: x * y

ikiyle_carp = carpma(2)
ucle_carp = carpma(3)
print(ikiyle_carp(18), ucle_carp(18))

Alıştırma 1: Verilen bir listedeki sayıların ortalamasını hesaplayan bir lambda ifadesi yazınız.

liste = [10, 20, 30, 40]
ortalama = lambda liste: sum(liste) / len(liste)
print(ortalama(liste))

Alıştırma 2: Verilen bir liste içindeki tek sayıları filtreleyen bir lambda ifadesi yazın.

liste = [1, 2, 3, 4, 5, 6, 7, 8, 9]
tek_sayilar = list(filter(lambda x: x % 2 == 1, liste))

print(tek_sayilar)

Alıştırma 3: Verilen bir liste içindeki negatif sayıları filtreleyen bir lambda ifadesi yazın.

Liste = [-1, 1, -2, 2, -3, 3, -4, 4, -5, 5]
negatif_sayilar = list(filter(lambda X: X < 0, Liste))
print(negatif_sayilar)

Alıştırma 4: Verilen listenin elemanları olan tuple'ları sayılara göre büyükten küçüğe sıralayınız.

Liste = [(5,"e"), (4,"d"), (3,"a"), (2,"c"), (1,"b")]
buyukten_kucuge = sorted(Liste, reverse=True)
print(buyukten_kucuge)

unsorted_list = [('English', 88), ('Science', 90), ('Maths', 97), ('Social sciences', 82)]
sorted_list = sorted(unsorted_list, reverse=True)
print(sorted_list)

func = lambda x: return x
print(func(2))

(lambda x: (x + 3) * 5 / 2) (3)

from functools import reduce
numbers = [1, 2, 3]
reduce(lambda x, y: x + y, numbers)



numbers = [1, 5, 8, 9, 11, 7]

def square(num):
    return num ** 2

result = list(map(square, numbers))
print(result)


Sırasıyla listenin elemanlarının karesi alındı ve çıktıya bastırıldı.

numbers = [1, 5, 8, 9, 11, 4]
result = list(map(lambda num: num ** 2, numbers))

print(result)
Map Alıştırmalar

Alıştırma 1: math modülünü kullanarak verilen listenin karekökünü hesaplayan fonksiyon yazınız.

numbers = [9, 16, 25, 36, 144]
def squer(num):
    return num ** 2
result = list(map(lambda num: num ** 2, numbers))
print(result)

Alıştırma 2: Verilen listedeki elemanların tek mi çift mi olduklarını liste olarak yazdırınız. (map ve lambda kullanınız.)

Örnek input:

numbers = [1, 2, 3, 4, 5]
numbers = list(filter(lambda x: x % 2 == 1, numbers))

print(numbers)

numbers = [1, 2, 3, 4, 5]
numbers = list(map(lambda x: x % 2 == 1, numbers))

print(numbers)

Burada istenilen listedeki elemanlardan hangileri 2'ye kalansız bölünür, yani modu 0 olur.

numbers = [1, 3, 5, 9, 10, 4]
result = list(filter(lambda num: num % 2 == 0, numbers))

print(result)

def karesini_al(x):
    return x**2
# print(karesini_al(5))

    sayilar = [*range(1,6)]
# print(sayilar)
# for index in range(len(sayilar)):
 sayilar[index] = karesini_al(sayilar[index])
#     print(sayilar)


sayilar = [*range(1,6)]
[map(karesini_al, sayilar)]
print(sayilar)

def cift_sayilari_filtrele (x):
    if x % 2 == 0:
        print(cift_sayilari_filtrele(4))

def cift_sayilari_filtrele(x):
    if x % 2 == 0:
        return True
    return False

print(cift_sayilari_filtrele(4))   # True


Gecen haftanin tekrari (29 kasim-6 aralik)

print("Python so easy")

variable casting - get teh type - case sensetive
x=7
y="python"

print(type(x))
print(type(y))
z= 'awsome'
print(z)


x=str(7)
y=int(7)
z=float(7)

print (x)
print(y)
print(z)


name=7
naMe="python"

print(name)
print(naMe) 

variable

_name="Fehmi"
name2="Murat"
my_name="Ayhan"


print(_name)
print(name2)
print(my_name)

Camel Case - Pascal Case - Snake Case

x,y,z="Banana","Appel","Grape"

print(x)
print(y)
print(z)

a=b=c="red"
print(a)
print(b)
print(c)

Varieble unpacking

colors=["white","black","blue","red","yellow" ]
x,y,z,a,b=colors

print(x)
print(y)
print(z)
print(a)
print(b)



def saati_saniyeye(saat):
    return saat * 60 *60 
print(saati_saniyeye)

def cevirici(celcius):
    f = celcuis 


    def ortalama (liste):
        sun(liste) / len(liste)

        print(ortalama([3, 5, 7]))


def indrim(fiyat, oran=10):
    return fiyat- (fiyat*oran/100)
son_fiyat = indrim(90)
print(son_fiyat)
