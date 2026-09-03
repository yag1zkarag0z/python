"""Token maliyeti hesaplama örneği."""


def calculate_token_cost(
    input_tokens: int,
    output_tokens: int,
    input_price_per_million: float,
    output_price_per_million: float,
) -> float:
    """Verilen token miktarlarının toplam maliyetini döndürür.

    Fiyatlar bir milyon token başına para birimi cinsindendir. Negatif değerler gerçek bir
    kullanımı temsil etmediğinden reddedilir.
    """
    values = (
        input_tokens,
        output_tokens,
        input_price_per_million,
        output_price_per_million,
    )
    if any(value < 0 for value in values):
        raise ValueError("Token miktarları ve fiyatlar negatif olamaz.")

    input_cost = input_tokens / 1_000_000 * input_price_per_million
    output_cost = output_tokens / 1_000_000 * output_price_per_million
    return input_cost + output_cost

