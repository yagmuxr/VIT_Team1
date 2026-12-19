import json
import os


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


def export_to_csv(books, filepath):
    """Kitapları CSV'ye yazar. (Görev #2)"""
    pass


def import_from_csv(filepath):
    """CSV'den kitap listesi döndürür. (Görev #2)"""
    pass
