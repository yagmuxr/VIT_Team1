def add_book(books):
    title = input("Kitap adı: ")
    author = input("Yazar adı: ")

    while True:
        try:
            year = int(input("Yayın yılı: "))
            break
        except ValueError:
            print("Lütfen sayı girin")

    genre = input("Kitap türü: ")

    book = {
        "title": title,
        "author": author,
        "year": year,
        "genre": genre
    }

    books.append(book)
    print("Kitap eklendi")


def view_books(books):
    if len(books) == 0:
        print("Kütüphane boş")
    else:
        print(f"--- Your Library ({len(books)} book) ---")

        for book in books:
            title = book["title"]
            author = book["author"]
            year = book["year"]
            genre = book["genre"]

            print(f"{title:<20} {author:<20} {year:<5} {genre}")


books = []

add_book(books)
view_books(books)