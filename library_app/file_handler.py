import json
import os
import csv


def load_library(filepath):
    if not os.path.exists(filepath):
        return []

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, UnicodeDecodeError):
        print("Uyarı: Kütüphane dosyası bozuk. Boş liste döndürülüyor.")
        return []
    except OSError as exc:
        print(f"Uyarı: Kütüphane dosyası okunamadı ({exc}). Boş liste döndürülüyor.")
        return []

    if not isinstance(data, list):
        print("Uyarı: Kütüphane verisi liste formatında değil. Boş liste döndürülüyor.")
        return []

    return data


def save_library(filepath, books):
    directory = os.path.dirname(filepath)
    if directory:
        os.makedirs(directory, exist_ok=True)

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(books, f, indent=2, ensure_ascii=False)


FIELDNAMES = ["title", "author", "year", "genre"]


def export_to_csv(books, filepath):
    """Kitap listesini başlık satırıyla birlikte CSV dosyasına yazar.

    Başarılıysa True, hata olursa False döndürür.
    """
    try:
        with open(filepath, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()
            writer.writerows(books)
        print(f"{len(books)} book(s) exported to {filepath}")
        return True
    except PermissionError:
        print(f"Error: No permission to write to '{filepath}'. Is the file open in another program?")
        return False
    except OSError as error:
        print(f"Error: Could not write to '{filepath}': {error}")
        return False


def import_from_csv(filepath):
    """CSV dosyasını okuyup kitap sözlüklerinden oluşan bir liste döndürür.

    Dosya yoksa veya biçimi yanlışsa boş liste döndürür.
    """
    books = []

    try:
        with open(filepath, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames is None or not set(FIELDNAMES).issubset(reader.fieldnames):
                print("Error: Invalid CSV format. Expected header: title,author,year,genre")
                return []

            for line_number, row in enumerate(reader, start=2):
                try:
                    book = {
                        "title": (row["title"] or "").strip(),
                        "author": (row["author"] or "").strip(),
                        "year": int(row["year"]),
                        "genre": (row["genre"] or "").strip(),
                    }
                except (ValueError, TypeError):
                    print(f"Warning: Row {line_number} skipped (year is not a valid number).")
                    continue

                if not book["title"]:
                    print(f"Warning: Row {line_number} skipped (title is empty).")
                    continue

                books.append(book)

    except FileNotFoundError:
        print(f"Error: File '{filepath}' was not found.")
        return []

    print(f"{len(books)} book(s) read from {filepath}")
    return books
