"""Ders 10 — Etkileşimli token maliyeti projesi için rehberli sürüm."""

# -----------------------------------------------------------------------------
# BÖLÜM A — ÇÖZÜLMÜŞ ÖRNEK: Kargo maliyeti
# -----------------------------------------------------------------------------
print("=== Çözülmüş örnek: Hesaplama, doğrulama ve rapor ===")


def calculate_shipping(weight_kg, price_per_kg):
    if weight_kg < 0 or price_per_kg < 0:
        raise ValueError("Değerler negatif olamaz")
    return weight_kg * price_per_kg


def build_shipping_report(weight_kg, cost):
    return f"Ağırlık: {weight_kg:.1f} kg | Kargo: {cost:.2f} TL"


shipping_cost = calculate_shipping(2.5, 40.0)
print(build_shipping_report(2.5, shipping_cost))
assert shipping_cost == 100.0

# -----------------------------------------------------------------------------
# BÖLÜM B — ANA GÖREV: AI token maliyeti
# -----------------------------------------------------------------------------


def calculate_cost(token_count, price_per_million):
    """TODO 1: Tek maliyet formülünü döndür."""
    return 0.0


def calculate_total_cost(input_tokens, output_tokens, input_price, output_price):
    """TODO 2: calculate_cost'u iki kez kullanıp toplamı döndür."""
    return 0.0


print("\n=== Ana görev: Token maliyeti ===")

# İlk sürümde simüle edilmiş metinler; çalışınca input satırlarıyla değiştir.
input_tokens_text = "500000"
output_tokens_text = "250000"
input_price_text = "2.0"
output_price_text = "8.0"

# TODO 3: Tokenları int, fiyatları float yap.
# TODO 4: Dört değerden biri negatifse hesaplama yapma.
# TODO 5: Input, output ve toplam maliyeti ayrı hesapla.
# TODO 6: Her maliyeti altı ondalık basamakla yazdır.

# BEKLENEN: input=1.000000, output=2.000000, toplam=3.000000.
# TESTLER: bütün değerler 0; tek taraf 0; her alan için negatif; büyük token değerleri.
