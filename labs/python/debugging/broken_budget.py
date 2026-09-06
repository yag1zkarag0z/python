"""Hata ayıklama laboratuvarı: BİLEREK bir mantık hatası içerir."""


def used_percent(budget, spent):
    remaining = budget - spent
    return remaining / budget * 100  # Breakpoint koy; hangi miktarın oranı hesaplanıyor?


if __name__ == "__main__":
    print(used_percent(2000, 900))
