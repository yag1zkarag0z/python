"""Ders 18 — Herhangi bir iterable için rehberli lazy batch generator."""

from collections.abc import Iterable, Iterator

# -----------------------------------------------------------------------------
# BÖLÜM A — ÇÖZÜLMÜŞ ÖRNEK: Karakterleri gruplama
# -----------------------------------------------------------------------------


def character_batches(text: str, size: int) -> Iterator[list[str]]:
    if size <= 0:
        raise ValueError("size pozitif olmalıdır")

    current: list[str] = []
    for character in text:
        current.append(character)
        if len(current) == size:
            yield current
            current = []

    if current:
        yield current


print("=== Çözülmüş örnek: Karakter batch'leri ===")
print(list(character_batches("abcdefg", 3)))
assert list(character_batches("abcdefg", 3)) == [["a", "b", "c"], ["d", "e", "f"], ["g"]]

# -----------------------------------------------------------------------------
# BÖLÜM B — ANA GÖREV: Generic batched
# -----------------------------------------------------------------------------


def batched[T](items: Iterable[T], size: int) -> Iterator[list[T]]:
    """Herhangi bir iterable'dan en fazla size elemanlı listeler üret."""
    # TODO 1: size <= 0 için ValueError üret.
    # TODO 2: Boş current_batch oluştur.
    # TODO 3: Her item'ı ekle; boyut size olunca yield et ve YENİ liste oluştur.
    # TODO 4: Döngü sonundaki eksik batch boş değilse yield et.
    _ = items, size
    yield from ()


# TODO 5: Şu kontrolleri tek tek çalıştır.
# assert list(batched([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]
# assert list(batched([], 3)) == []
# assert list(batched((n for n in range(5)), 2)) == [[0, 1], [2, 3], [4]]
# try: list(batched([1], 0)) -> ValueError beklenir.

# KRİTİK KURAL: items değerini list(items) ile baştan tüketme; lazy davranış bozulur.
