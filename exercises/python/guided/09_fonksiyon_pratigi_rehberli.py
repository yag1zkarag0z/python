"""Ders 09 — Küçük ve birleşebilir fonksiyonlar için rehberli pratik."""

# -----------------------------------------------------------------------------
# BÖLÜM A — ÇÖZÜLMÜŞ ÖRNEK: Dikdörtgen raporu
# -----------------------------------------------------------------------------
print("=== Çözülmüş örnek: Küçük fonksiyonları birleştirme ===")


def calculate_area(width, height):
    """Dikdörtgen alanını döndür."""
    return width * height


def size_label(area):
    """Alana göre küçük/büyük etiketi döndür."""
    if area >= 20:
        return "büyük"
    return "küçük"


def build_rectangle_report(width, height):
    """İlk iki fonksiyonu kullanarak rapor döndür."""
    area = calculate_area(width, height)
    label = size_label(area)
    return f"{width}x{height} alan={area}, etiket={label}"


print(build_rectangle_report(5, 4))
assert calculate_area(5, 4) == 20
assert size_label(20) == "büyük"

# -----------------------------------------------------------------------------
# BÖLÜM B — ANA GÖREV: Öğrenci raporu
# -----------------------------------------------------------------------------


def calculate_average(scores):
    """TODO 1: Toplamı eleman sayısına bölüp ortalamayı döndür."""
    return 0.0


def grade_label(average):
    """TODO 2: 85+ Çok iyi, 70+ İyi, 50+ Geçer, diğerinde Başarısız."""
    return ""


def build_report(student_name, scores):
    """TODO 3: İlk iki fonksiyonu çağırıp okunabilir f-string döndür."""
    return ""


# TODO 4: Normal, sınır ve düşük not listeleriyle çağır.
print("\n=== Ana görev: Öğrenci raporu ===")
print(build_report("Ada", [80, 90, 100]))

# ÇÖZÜM SONRASI KONTROLLER
# assert calculate_average([80, 90, 100]) == 90
# assert grade_label(85) == "Çok iyi"
# assert grade_label(70) == "İyi"
# assert grade_label(50) == "Geçer"
# assert grade_label(49) == "Başarısız"
# Boş scores listesinin davranışını ayrıca seç ve açıkla.
