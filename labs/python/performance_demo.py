"""Aynı sonucu üreten iki yaklaşımı farklı veri boyutlarında karşılaştır."""

from timeit import repeat


def unique_slow(values):
    result = []
    for value in values:
        if value not in result:
            result.append(value)
    return result


def unique_fast(values):
    seen = set()
    result = []
    for value in values:
        if value not in seen:
            seen.add(value)
            result.append(value)
    return result


def main():
    for size in (1000, 2000, 4000):
        values = list(range(size))
        assert unique_slow(values) == unique_fast(values)
        timings = [
            min(repeat(lambda fn=fn, values=values: fn(values), repeat=3, number=1))
            for fn in (unique_slow, unique_fast)
        ]
        print(size, dict(zip(("liste", "set"), timings, strict=True)))


if __name__ == "__main__":
    main()
