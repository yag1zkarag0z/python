"""Ders 06 — Koşullar ve sınır değerleri için rehberli not değerlendirici."""

# -----------------------------------------------------------------------------
# BÖLÜM A — ÇÖZÜLMÜŞ ÖRNEK: Sıcaklık etiketi
# -----------------------------------------------------------------------------
print("=== Çözülmüş örnek: Sıcaklık etiketi ===")

temperature = 24

# Önce geçersiz değer, sonra yüksekten düşüğe eşikler kontrol edilir.
if temperature < -90 or temperature > 60:
    temperature_label = "Geçersiz"
elif temperature >= 30:
    temperature_label = "Sıcak"
elif temperature >= 20:
    temperature_label = "Ilık"
elif temperature >= 10:
    temperature_label = "Serin"
else:
    temperature_label = "Soğuk"

print(temperature, temperature_label)
assert temperature_label == "Ilık"

# -----------------------------------------------------------------------------
# BÖLÜM B — ANA GÖREV: Not değerlendirici
# -----------------------------------------------------------------------------
print("\n=== Ana görev: Not değerlendirici ===")

# Önce sabit değerle çalış; sonra input satırını aç.
score_text = "84"
# score_text = input("Not: ")
score = int(score_text)
result = "TODO"

# TODO 1: 0'dan küçük VEYA 100'den büyükse "Geçersiz puan".
# TODO 2: Kalan geçerli değerlerde eşikleri yüksekten düşüğe yaz:
#          85+ Çok iyi, 70+ İyi, 50+ Geçer, diğerleri Başarısız.
# TODO 3: result değerini yalnızca bir kez, zincirden sonra yazdır.

print("Sonuç:", result)

# SINIR TESTLERİ
# -1, 0, 49, 50, 69, 70, 84, 85, 100, 101
# Her değer tam olarak bir sonuç üretmeli. Özellikle 0, 69, 70 ve 85'i kontrol et.
