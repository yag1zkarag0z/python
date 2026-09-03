"""Ders 12: Aliasing, shallow copy ve iç içe mutable veri deneyi.

Aynı dict'i gösteren iki isim oluşturup iç listeyi değiştir. Sonra `.copy()` ile dış dict'i
kopyala ve iç listenin hâlâ paylaşıldığını göster. Her çıktıdan önce tahminini yorum olarak yaz.
"""

original_config = {
    "model": "small",
    "layers": [64, 32],
}

# TODO: alias ve shallow_copy isimlerini oluşturup üç deney yap.

