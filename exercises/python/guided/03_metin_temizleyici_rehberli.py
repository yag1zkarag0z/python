"""Ders 03 — String metotları için rehberli metin temizleyici."""

# -----------------------------------------------------------------------------
# BÖLÜM A — ÇÖZÜLMÜŞ ÖRNEK: Ders adını URL parçasına çevirme
# -----------------------------------------------------------------------------
print("=== Çözülmüş örnek: Ders adı temizleme ===")

raw_course_name = "  Python Veri Analizi  "

# Metot zinciri soldan sağa ilerler.
without_edge_spaces = raw_course_name.strip()
lowercase_name = without_edge_spaces.lower()
course_slug = lowercase_name.replace(" ", "-")

print("Ham değer:", repr(raw_course_name))
print("1. strip:", repr(without_edge_spaces))
print("2. lower:", lowercase_name)
print("3. replace:", course_slug)

assert course_slug == "python-veri-analizi"
# String immutable olduğu için ham değer değişmedi.
assert raw_course_name == "  Python Veri Analizi  "

# -----------------------------------------------------------------------------
# BÖLÜM B — ANA GÖREV: Model adı temizleme
# -----------------------------------------------------------------------------
print("\n=== Ana görev: Model adı temizleme ===")

raw_model_name = "  My Example Model  "

# TODO 1: Kenar boşluklarını kaldır ve ara değişkende tut.
trimmed_name = ""
# TODO 2: Sonucu küçük harfe dönüştür.
lowercase_model_name = ""
# TODO 3: İç boşlukları tireyle değiştir.
cleaned_model_name = ""
# TODO 4: Ham ve temiz değerleri repr/f-string ile yazdır.

print("Ham:", repr(raw_model_name))
print(f"Temiz model adı: {cleaned_model_name}")

# BEKLENEN: my-example-model
# Çözümden sonra aç:
# assert cleaned_model_name == "my-example-model"
# assert raw_model_name == "  My Example Model  "

# EK DENEYLER: Baştaki/sondaki boşluğu kaldır; tamamen büyük bir ad; tek kelimelik ad.
