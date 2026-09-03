"""Ders 04 — input ve tip dönüşümü için rehberli yaş hesaplayıcı."""

# -----------------------------------------------------------------------------
# BÖLÜM A — ÇÖZÜLMÜŞ ÖRNEK: Dikdörtgen alanı
# -----------------------------------------------------------------------------
print("=== Çözülmüş örnek: Simüle edilmiş kullanıcı girdisi ===")

# input her zaman str döndürdüğü için önce ham metni temsil ediyoruz.
width_text = "8.5"
height_text = "4"

width = float(width_text)
height = float(height_text)
area = width * height

print(width_text, type(width_text))
print(width, type(width))
print(f"Alan: {area:.2f}")
assert area == 34.0

# -----------------------------------------------------------------------------
# BÖLÜM B — ANA GÖREV: Yaş hesaplayıcı
# -----------------------------------------------------------------------------
print("\n=== Ana görev: Yaş hesaplayıcı ===")

# İlk denemede bu simüle değerleri kullan. Hesap çalışınca altlarındaki input satırlarını aç.
name = "Ada"
age_text = "20"
# name = input("Adın: ").strip()
# age_text = input("Yaşın: ")

# TODO 1: age_text değerini int yap.
age = 0
# TODO 2: Gelecek yıl ve beş yıl sonraki yaşı hesapla.
next_year_age = 0
age_after_five_years = 0
# TODO 3: Adı ve iki sonucu tek, okunabilir f-string mesajında yazdır.

print(f"{name}, gelecek yıl {next_year_age}, beş yıl sonra {age_after_five_years} yaşındasın.")

# BEKLENEN (Ada, 20): gelecek yıl 21, beş yıl sonra 25.
# Çözümden sonra aç:
# assert age == 20
# assert next_year_age == 21
# assert age_after_five_years == 25

# TESTLER: "0", "18", "99". "yirmi" girdisinin neden ValueError verdiğini not et.
