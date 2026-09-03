"""Ders 18: Lazy batch generator.

Herhangi bir iterable'dan en fazla `size` elemanlı listeler yield et. Tüm girdiyi baştan listeye
çevirme. `size <= 0` için ValueError üret ve son eksik batch'i de yield et.
"""

from collections.abc import Iterable, Iterator


def batched[T](items: Iterable[T], size: int) -> Iterator[list[T]]:
    # TODO: current_batch listesi tut ve doldukça yield et.
    current_batch: list[T] = []
    for item in items:
        current_batch.append(item)

    if current_batch:
        yield current_batch


# TODO: Liste ve generator girdileriyle ayrı ayrı dene.

