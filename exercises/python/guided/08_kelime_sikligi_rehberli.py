"""Ders 08 — Dict ve set için rehberli kelime sıklığı."""

# -----------------------------------------------------------------------------
# BÖLÜM A — ÇÖZÜLMÜŞ ÖRNEK: Harf sıklığı
# -----------------------------------------------------------------------------
print("=== Çözülmüş örnek: Harf sıklığı ===")

word = "banana"
letter_frequencies = {}

for letter in word:
    if letter in letter_frequencies:
        letter_frequencies[letter] = letter_frequencies[letter] + 1
    else:
        letter_frequencies[letter] = 1

unique_letters = set(word)
print("Sıklık:", letter_frequencies)
print("Benzersiz:", unique_letters)
assert letter_frequencies == {"b": 1, "a": 3, "n": 2}

# Mantık: İlk görülmede anahtar 1 ile başlar; sonraki görülmelerde eski sayı 1 artar.

# -----------------------------------------------------------------------------
# BÖLÜM B — ANA GÖREV: Kelime sıklığı
# -----------------------------------------------------------------------------
print("\n=== Ana görev: Kelime sıklığı ===")

text = "model veri model python veri model"

# TODO 1: Metni küçük harfe çevirip .split() ile words listesi oluştur.
words = []
# TODO 2: Boş frequencies dict'i oluştur.
frequencies = {}
# TODO 3: Her kelime için varsa sayacı artır, yoksa 1 ile başlat.
# TODO 4: words listesini set'e çevirip unique_words oluştur.
unique_words = set()
# TODO 5: Dict'i, set'i ve benzersiz sayısını yazdır.

print("Frekanslar:", frequencies)
print("Benzersiz kelimeler:", unique_words)
print("Benzersiz sayı:", len(unique_words))

# BEKLENEN FREKANSLAR: model=3, veri=2, python=1.
# EK TESTLER: boş metin, tek kelime, tamamen tekrar eden metin, büyük/küçük harf karışımı.
