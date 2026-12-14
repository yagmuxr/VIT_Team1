# VIT_Team1 – Personal Library Manager 📚

Python Modülü 3. hafta ödevi: kitap koleksiyonunu yöneten bir konsol programı.

## 👥 Görev dağılımı

Görevlerin tamamı **[Proje board'unda](https://github.com/users/yagmuxr/projects/5/views/2)** duruyor. Her görevin içinde yazman gereken fonksiyonlar madde madde yazıyor. Kendi görevini **Issues** sekmesinden de açabilirsin.

| # | Görev | Dosya | Fonksiyonlar |
|---|---|---|---|
| #1 | Proje iskeleti + main.py | `main.py` | `main_menu()`, `main()` |
| #2 | CSV dışa/içe aktarma | `library_app/file_handler.py` | `export_to_csv()`, `import_from_csv()` |
| #3 | Kitap ekleme + listeleme | `library_app/book_operations.py` | `add_book()`, `view_books()` |
| #4 | Kitap arama + silme | `library_app/book_operations.py` | `search_books()`, `delete_book()` |
| #5 | JSON okuma/yazma | `library_app/file_handler.py` | `load_library()`, `save_library()` |
| #6 | Online kitap arama (ödevin bonus kısmı) | `library_app/api_lookup.py` | `lookup_book()` |

⚠️ **#1 bitmeden başlama.** #1 tüm dosyaları boş fonksiyonlarla oluşturacak, sen sadece kendi fonksiyonlarının içini dolduracaksın.

## 📁 Proje yapısı

```
library_app/
├── __init__.py
├── file_handler.py      <-- JSON ve CSV okuma/yazma
├── book_operations.py   <-- ekleme/arama/silme/listeleme
└── api_lookup.py        <-- online kitap arama
main.py                  <-- programı bu dosya çalıştırır
data/
└── library.json         <-- program ilk çalışınca kendisi oluşur
```

---

# 🧭 Git ve GitHub rehberi (adım adım)

Git hiç kullanmadıysan sorun değil. Bu adımları sırayla yap.

**Kısaca mantık:**
- **Repo:** projenin GitHub'daki klasörü.
- **Clone:** repoyu kendi bilgisayarına indirmek.
- **Branch:** projenin senin üzerinde çalıştığın kopyası. Başkasının kodunu bozmazsın.
- **Commit:** yaptığın değişikliği kaydetmek ("oyunu kaydetmek" gibi).
- **Push:** kaydettiklerini GitHub'a göndermek.
- **Pull Request (PR):** "Benim branch'imi ana projeye ekler misiniz?" isteği. Takım lideri kontrol edip ekler (merge).

## 0️⃣ Bir kerelik kurulum

1. **GitHub daveti:** E-postana veya [github.com/notifications](https://github.com/notifications) adresine gelen VIT_Team1 davetini **kabul et**. Kabul etmezsen push yapamazsın.
2. **Git'i kur:** [git-scm.com/downloads](https://git-scm.com/downloads). Windows'ta kurulumda hep "Next" demen yeterli.
3. **VS Code'u kur:** [code.visualstudio.com](https://code.visualstudio.com). Python yüklü değilse onu da kur: [python.org](https://www.python.org/downloads/). Windows'ta "Add Python to PATH" kutusunu işaretle.
4. **Terminali aç:** Windows'ta **Git Bash**, Mac'te **Terminal**. Ya da VS Code'da üst menüden **Terminal → New Terminal**.
5. **Git'e kendini tanıt** (kendi bilgilerinle, bir kere yapman yeterli):
   ```bash
   git config --global user.name "Adın Soyadın"
   git config --global user.email "github-mailin@ornek.com"
   ```
6. **requests kütüphanesini kur** (sadece #6 için gerekli):
   ```bash
   pip install requests
   ```

## 1️⃣ Repoyu bilgisayarına indir (clone)

Bunu sadece bir kere yaparsın.

```bash
cd Desktop
git clone https://github.com/yagmuxr/VIT_Team1.git
cd VIT_Team1
```

Artık masaüstünde `VIT_Team1` klasörü var. VS Code'da **File → Open Folder** ile bu klasörü aç.

## 2️⃣ Çalışmaya başlamadan önce: en güncel hali al

Her çalışmaya oturduğunda önce bunu yap:

```bash
git checkout main
git pull
```

## 3️⃣ Kendine bir branch aç

Branch adına görev numaranı ve kısa bir isim yaz, boşluk kullanma:

```bash
git checkout -b gorev-3-kitap-ekleme
```

`git branch` yazınca yanında `*` olan satır şu an hangi branch'te olduğunu gösterir. **Asla `main` üzerinde kod yazma.**

## 4️⃣ Kodunu yaz ve dene

- Sadece **kendi görevindeki fonksiyonları** doldur. Başkasının fonksiyonuna dokunma.
- Fonksiyon isimlerini ve parametreleri değiştirme.
- Programı denemek için:
  ```bash
  python main.py
  ```
  (Mac'te `python3 main.py`)

## 5️⃣ Değişikliklerini kaydet (commit)

```bash
git status                 # hangi dosyaları değiştirdiğini gösterir (kırmızı = henüz eklenmemiş)
git add .                  # değişiklikleri commit'e hazırla
git commit -m "add_book ve view_books yazildi (#3)"
```

Commit mesajında ne yaptığını kısaca yaz. Sonuna görev numaranı ekle.

## 6️⃣ GitHub'a gönder (push)

İlk push'ta branch adını yaz:

```bash
git push -u origin gorev-3-kitap-ekleme
```

Sonraki push'larda sadece `git push` yazman yeterli.

> 🔑 **Giriş isterse:** Windows'ta bir pencere açılır, "Sign in with your browser" de. Mac'te şifre sorarsa GitHub şifren çalışmaz, **token** gerekir: GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic) → *Generate new token*. "repo" kutusunu işaretle, çıkan token'ı şifre yerine yapıştır.

## 7️⃣ Pull Request (PR) aç

1. [github.com/yagmuxr/VIT_Team1](https://github.com/yagmuxr/VIT_Team1) adresine git.
2. Sarı kutuda **"Compare & pull request"** butonuna bas. Çıkmazsa **Pull requests → New pull request**, sonra "compare" kısmından kendi branch'ini seç.
3. Açıklamaya `Closes #3` yaz (kendi görev numaranla). PR merge edilince görev otomatik kapanır.
4. **Create pull request**'e bas.
5. Takım lideri kodunu kontrol edip merge eder. Düzeltme isterse 8. adıma geç.

## 8️⃣ Düzeltme istenirse

Aynı branch'te kalıp düzelt, sonra:

```bash
git add .
git commit -m "duzeltme yapildi"
git push
```

Yeni PR açmana gerek yok, mevcut PR kendiliğinden güncellenir.

## 9️⃣ PR'ın merge edildikten sonra

```bash
git checkout main
git pull
```

Böylece herkesin kodu senin bilgisayarına da gelir.

---

## 🆘 Sık karşılaşılan hatalar

| Hata | Çözüm |
|---|---|
| `Permission denied` / `403` | Repo davetini kabul etmemişsin (Adım 0.1). |
| `rejected ... (fetch first)` | Başkası senden önce push yapmış. Önce `git pull`, sonra tekrar `git push`. |
| `not a git repository` | Yanlış klasördesin. `cd VIT_Team1` yap. |
| `ModuleNotFoundError: library_app` | `main.py`'yi `VIT_Team1` klasörünün içinden çalıştır. |
| `ModuleNotFoundError: requests` | `pip install requests` |
| Yanlışlıkla `main` üzerinde değişiklik yaptın | Commit etmeden önce `git checkout -b yeni-branch-adi` yaz, değişikliklerin yeni branch'e taşınır. |
| Takıldın | Takım grubuna **hata mesajının ekran görüntüsüyle** yaz. 🙂 |

## ✅ Teslim checklist'i (ödevden)

- [ ] Kod `library_app/file_handler.py`, `library_app/book_operations.py`, `main.py` (ve `api_lookup.py`) dosyalarına bölünmüş
- [ ] `main.py`, mantığı `library_app`'ten import ediyor
- [ ] Kütüphane her değişiklikten sonra `data/library.json`'a kaydediliyor
- [ ] Eksik dosya, bozuk JSON, yanlış sayı girişi, olmayan CSV ve olmayan kitabı silme durumlarında program çökmüyor
- [ ] CSV dışa ve içe aktarma çalışıyor
- [ ] En az 3 farklı `except` bloğu var
