def add_book(books):
    """Kitap ekler. (Görev #3)"""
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
    """Kitapları listeler. (Görev #3)"""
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


def search_books(books):
    """Kitap arar. (Görev #4)"""
    pass


def delete_book(books):
    """Sildiyse True, silmediyse False döndürür. (Görev #4)"""
    pass