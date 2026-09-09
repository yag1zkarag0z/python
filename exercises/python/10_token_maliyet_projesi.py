"""Ders 10: Etkileşimli AI token maliyeti hesaplayıcı.

Input/output token miktarı ile milyon token fiyatlarını kullanıcıdan al. Negatif değerleri reddet.
Input, output ve toplam maliyeti altı ondalık basamakla yazdır.
"""
input_tokens = "500000"
output_tokens = "250000"
input_price = "2.0"
output_price = "8.0"
def calculate_cost(token_count, price_per_million):
    if token_count < 0 or price_per_million < 0:
        raise ValueError("Token sayısı ve fiyat negatif olamaz.")

    return token_count / 1_000_000 * price_per_million


def calculate_total_cost(input_tokens, output_tokens, input_price, output_price):
    input_cost = calculate_cost(input_tokens, input_price)
    output_cost = calculate_cost(output_tokens, output_price)

    return input_cost + output_cost


try:
    input_tokens = int(input("Input token sayısı: "))
    output_tokens = int(input("Output token sayısı: "))
    input_price = float(input("Input milyon token fiyatı: "))
    output_price = float(input("Output milyon token fiyatı: "))

    total_cost = calculate_total_cost(
        input_tokens, output_tokens, input_price, output_price
    )

    input_cost = calculate_cost(input_tokens, input_price)
    output_cost = calculate_cost(output_tokens, output_price)

    print(f"Input maliyeti: {input_cost:.6f}")
    print(f"Output maliyeti: {output_cost:.6f}")
    print(f"Toplam maliyet: {total_cost:.6f}")

except ValueError as error:
    print(f"Geçersiz giriş: {error}")