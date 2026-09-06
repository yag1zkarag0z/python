"""Küçük ve test edilebilir CLI örneği."""

import argparse


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Dakikayı saate dönüştür")
    parser.add_argument("--minutes", type=int, required=True)
    args = parser.parse_args(argv)
    if args.minutes < 0:
        parser.error("minutes negatif olamaz")
    print(f"{args.minutes / 60:.2f} saat")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
