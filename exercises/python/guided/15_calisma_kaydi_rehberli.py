"""Ders 15 — Dosya ve JSON için rehberli çalışma kaydı."""

import json
from pathlib import Path
from tempfile import TemporaryDirectory

# -----------------------------------------------------------------------------
# BÖLÜM A — ÇÖZÜLMÜŞ ÖRNEK: Görevleri JSON'a yaz ve oku
# -----------------------------------------------------------------------------


def save_tasks(path: Path, tasks: list[dict[str, object]]) -> None:
    json_text = json.dumps(tasks, ensure_ascii=False, indent=2)
    path.write_text(json_text, encoding="utf-8")


def load_tasks(path: Path) -> list[dict[str, object]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise ValueError("JSON üst yapısı liste olmalıdır")
    return data


print("=== Çözülmüş örnek: Geçici JSON dosyası ===")
with TemporaryDirectory() as temp_directory:
    example_path = Path(temp_directory) / "tasks.json"
    example_tasks: list[dict[str, object]] = [
        {"title": "Notebook oku", "done": True},
        {"title": "Alıştırma çöz", "done": False},
    ]
    save_tasks(example_path, example_tasks)
    restored_tasks = load_tasks(example_path)
    print(restored_tasks)
    assert restored_tasks == example_tasks

# -----------------------------------------------------------------------------
# BÖLÜM B — ANA GÖREV: Çalışma kayıtları
# -----------------------------------------------------------------------------


def save_sessions(path: Path, sessions: list[dict[str, object]]) -> None:
    """TODO 1: UTF-8, ensure_ascii=False ve indent=2 ile JSON yaz."""
    _ = path, sessions


def load_sessions(path: Path) -> list[dict[str, object]]:
    """TODO 2: Dosyayı oku, JSON'u parse et ve üst yapının liste olduğunu doğrula."""
    _ = path
    return []


# TODO 3: date/topic/minutes alanlı en az üç kayıt oluştur.
# TODO 4: TemporaryDirectory içinde yaz, tekrar oku.
# TODO 5: Toplam dakika ve benzersiz konu sayısını hesapla.
# TODO 6: Olmayan dosyada FileNotFoundError mesajını yönet.
# TODO 7: Bozuk JSON'da json.JSONDecodeError mesajını ayrı yönet.

# TESTLER: boş liste; tek kayıt; Türkçe karakter; negatif dakika doğrulaması; bozuk üst yapı.
