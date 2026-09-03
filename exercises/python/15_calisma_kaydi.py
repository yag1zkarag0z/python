"""Ders 15: JSON çalışma kaydı.

Çalışma oturumlarını JSON dosyasına yaz. Dosyayı tekrar okuyup toplam dakikayı ve benzersiz konu
sayısını hesapla. Dosya bulunamadığında ve JSON bozuk olduğunda anlaşılır hata göster.
"""

import json
from pathlib import Path


def save_sessions(path: Path, sessions: list[dict[str, object]]) -> None:
    # TODO: json.dumps ve path.write_text kullan.
    _ = path, sessions, json


def load_sessions(path: Path) -> list[dict[str, object]]:
    # TODO: Dosyayı okuyup JSON verisini döndür.
    _ = path
    return []


# TODO: Örnek kayıtlar oluştur, yaz, oku ve özetle.

