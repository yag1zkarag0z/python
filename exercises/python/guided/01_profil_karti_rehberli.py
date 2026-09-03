"""Ders 01 — Değişkenler ve tipler için rehberli profil kartı.

Sıra: çözülmüş örneği tahmin et -> çalıştır -> adımları oku -> ana görevi tamamla.
"""

# -----------------------------------------------------------------------------
# BÖLÜM A — ÇÖZÜLMÜŞ ÖRNEK: Kitap kartı
# -----------------------------------------------------------------------------
# 1. Her bilgiye ne tuttuğunu anlatan bir isim veriyoruz.
book_title = "Python Başlangıç"
page_count = 240
price = 189.90
is_finished = False
review = None

# 2. Etiket ile değişkeni birlikte yazdırıyoruz.
print("=== Çözülmüş örnek: Kitap kartı ===")
print("Kitap:", book_title)
print("Sayfa:", page_count)
print("Fiyat:", price)
print("Bitti mi?", is_finished)
print("İnceleme:", review)

# 3. Tipleri gözlemliyoruz: str, int, float, bool ve NoneType.
print("Tipler:")
print(type(book_title), type(page_count), type(price), type(is_finished), type(review))

# -----------------------------------------------------------------------------
# BÖLÜM B — ANA GÖREV: Kendi öğrenme profilin
# -----------------------------------------------------------------------------
print("\n=== Ana görev: Öğrenme profili ===")

# TODO 1: Aşağıdaki örnek değerleri kendine göre değiştir.
student_name = "Adını yaz"
weekly_hours = 0
target_role = "Hedef rolünü yaz"
progress_ratio = 0.0
is_beginner = True
first_project = None

# TODO 2: Altı değişkeni açıklayıcı etiketlerle yazdır.
print("Öğrenci:", student_name)
print("Haftalık saat:", weekly_hours)
print("Hedef rol:", target_role)
print("İlerleme oranı:", progress_ratio)
print("Başlangıç seviyesi:", is_beginner)
print("İlk proje:", first_project)

# TODO 3: Her değişkenin tipini ayrı satırda yazdır.
# TODO 4: weekly_hours değerine 2 ekleyerek yeniden ata ve eski/yeni sonucu karşılaştır.

# KONTROL LİSTESİ
# [ ] En az bir str, int, float, bool ve None kullandım.
# [ ] İsimler snake_case ve anlamlı.
# [ ] Sayıları tırnak içine almadım.
# [ ] Kodu bakmadan ikinci kez yazabildim.
