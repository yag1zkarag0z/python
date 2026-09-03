"""Ders 02 — Sayısal işlemler için rehberli bütçe hesaplayıcı."""

# -----------------------------------------------------------------------------
# BÖLÜM A — ÇÖZÜLMÜŞ ÖRNEK: Gezi bütçesi
# -----------------------------------------------------------------------------
print("=== Çözülmüş örnek: Gezi bütçesi ===")

trip_budget = 5_000.0
transport_cost = 1_200.0
hotel_cost = 1_800.0
food_cost = 750.0

# 1. Aynı türdeki giderleri topluyoruz.
trip_total = transport_cost + hotel_cost + food_cost
# 2. Bütçeden toplam gideri çıkarıyoruz.
trip_remaining = trip_budget - trip_total
# 3. Kullanılan miktarı bütçeye bölüp 100 ile çarpıyoruz.
trip_used_percent = trip_total / trip_budget * 100

print(f"Toplam gider: {trip_total:.2f} TL")
print(f"Kalan bütçe: {trip_remaining:.2f} TL")
print(f"Kullanılan oran: %{trip_used_percent:.1f}")

# Beklenen: 3750 TL gider, 1250 TL kalan, %75 kullanım.
assert trip_total == 3_750.0
assert trip_remaining == 1_250.0
assert trip_used_percent == 75.0

# -----------------------------------------------------------------------------
# BÖLÜM B — ANA GÖREV: Öğrenme bütçesi
# -----------------------------------------------------------------------------
print("\n=== Ana görev: Öğrenme bütçesi ===")

monthly_budget = 2_000.0
course_cost = 450.0
book_cost = 300.0
tool_cost = 150.0

# TODO 1: Üç gideri topla. Kalan bütçeyi değil, kullanılan tutarı hesapla.
total_cost = 0.0
# TODO 2: monthly_budget değerinden total_cost değerini çıkar.
remaining_budget = 0.0
# TODO 3: total_cost / monthly_budget * 100 formülünü kullan.
used_percent = 0.0

# TODO 4: Üç sonucu f-string ile, para değerlerini iki basamakla yazdır.
print(f"Toplam gider: {total_cost:.2f} TL")
print(f"Kalan bütçe: {remaining_budget:.2f} TL")
print(f"Kullanılan oran: %{used_percent:.1f}")

# BEKLENEN: 900.00 TL, 1100.00 TL ve %45.0.
# Çözümden sonra aç:
# assert total_cost == 900.0
# assert remaining_budget == 1_100.0
# assert used_percent == 45.0

# EK DENEYLER
# 1. Giderlerin tamamını 0 yap.
# 2. Gider toplamını bütçeye eşitle.
# 3. Gider toplamını bütçeden büyük yap; negatif kalan ne anlama geliyor?
