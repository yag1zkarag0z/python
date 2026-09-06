"""Öğrencinin seçtiği bağımsız görevi sınırlı süreli ayrı süreçte değerlendir."""

from __future__ import annotations

import argparse
import asyncio
import contextlib
import copy
import dataclasses
import io
import json
import logging
import math
import sqlite3
import subprocess
import sys
import types
from pathlib import Path
from typing import Any

from lesson_catalog import LESSONS

ROOT = Path(__file__).resolve().parents[1]
PRACTICE = ROOT / "notebooks/01_python"


class IncompleteError(Exception):
    """Henüz öğrenci yanıtı bulunmuyor."""


def compare(actual: Any, expected: Any) -> None:
    """İç içe sonuçları ve float toleransını davranış sözleşmesiyle karşılaştır."""
    if isinstance(expected, dict):
        assert isinstance(actual, dict), f"dict bekleniyor, gelen: {actual!r}"
        assert actual.keys() == expected.keys(), f"Alanlar farklı: {actual!r}"
        for key in expected:
            compare(actual[key], expected[key])
    elif isinstance(expected, list):
        assert isinstance(actual, list), f"list bekleniyor, gelen: {actual!r}"
        assert len(actual) == len(expected), f"Uzunluk: {len(actual)}, beklenen {len(expected)}"
        for value, reference in zip(actual, expected, strict=True):
            compare(value, reference)
    elif isinstance(expected, (int, float)) and not isinstance(expected, bool):
        assert isinstance(actual, (int, float)) and not isinstance(actual, bool)
        assert math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-9), (
            f"Beklenen {expected!r}, gelen {actual!r}"
        )
    else:
        assert actual == expected, f"Beklenen {expected!r}, gelen {actual!r}"


def call_special(number: int, fn: Any, given: dict[str, Any]) -> Any:
    """Konunun kritik davranışını gerçek öğrenci nesnesi üzerinde ölç."""
    if number == 17:
        obj = fn(**given)
        assert dataclasses.is_dataclass(obj), "StudySession dataclass olmalı"
        return obj.hours
    if number == 18:
        return list(fn(iter(given["items"]), given["size"]))
    if number == 19:
        logger = logging.getLogger("practice")
        buffer = io.StringIO()
        handler = logging.StreamHandler(buffer)
        old_level = logger.level
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
        try:
            result = fn(**given)
            assert "count_validated" in buffer.getvalue(), "Başarı olayı loglanmadı"
            return result
        finally:
            logger.removeHandler(handler)
            logger.setLevel(old_level)
    if number == 21:
        result = fn(**given)
        assert callable(result), "Bir fonksiyon döndürmelisin"
        another = fn(10)
        assert another(4) == 40, "İkinci closure yanlış"
        return result(4)
    if number == 23:
        with fn() as buffer:
            buffer.write("python")
            assert not buffer.closed
        assert buffer.closed, "Normal çıkışta kaynak açık kaldı"
        try:
            with fn() as failed_buffer:
                raise RuntimeError("deney")
        except RuntimeError:
            assert failed_buffer.closed, "Hata çıkışında kaynak açık kaldı"
        else:
            raise AssertionError("Context manager hatayı yuttu")
        return "closed"
    if number == 24:
        obj = fn(**given)
        assert len(obj) == len(given["songs"])
        original = list(obj)
        obj.add("new")
        assert list(obj) == original + ["new"]
        assert given["songs"] == original, "Girdi listesi paylaşılıyor"
        try:
            obj.add("")
        except ValueError:
            pass
        else:
            raise AssertionError("Boş şarkı reddedilmedi")
        return original
    if number == 25:
        events = iter(given["statuses"])
        calls = []

        def get(url: str, *, timeout: int) -> tuple[int, dict[str, bool]]:
            assert url == "http://example.test/data" and timeout == 2
            event = next(events)
            calls.append(event)
            if event == "timeout":
                raise TimeoutError("simüle timeout")
            return event, {"ok": True}

        try:
            result = fn(get, "http://example.test/data", attempts=3)
        except ValueError:
            assert len(calls) == len(given["statuses"]), (
                f"Beklenen çağrı sayısı {len(given['statuses'])}, gelen {len(calls)}"
            )
            raise
        assert len(calls) == len(given["statuses"]), "İstek sayısı sözleşmeye uymuyor"
        return result
    if number == 26:
        with contextlib.closing(sqlite3.connect(":memory:")) as connection:
            connection.execute("CREATE TABLE sessions(topic TEXT, minutes INTEGER)")
            connection.executemany(
                "INSERT INTO sessions VALUES (?, ?)", [("python", 20), ("python", 10), ("sql", 15)]
            )
            result = fn(connection, given["topic"])
            assert connection.execute("SELECT COUNT(*) FROM sessions").fetchone()[0] == 3
            return result
    if number == 27:

        async def scenario() -> Any:
            running = 0
            peak = 0

            async def job(value: int) -> int:
                nonlocal running, peak
                running += 1
                peak = max(peak, running)
                try:
                    await asyncio.sleep(0.005)
                    return value
                finally:
                    running -= 1

            jobs = [lambda value=i: job(value) for i in range(given["count"])]
            result = await fn(jobs, given["limit"])
            assert peak <= given["limit"], f"Eşzamanlı iş sınırı aşıldı: {peak}"
            if given["count"] > 1 and given["limit"] > 1:
                assert peak > 1, "İşler tamamen sıralı; eşzamanlı çalıştır"
            return result

        return asyncio.run(scenario())
    return fn(**given)


def invariant_checks(number: int, fn: Any) -> None:
    if number == 12:
        profile = {"skills": ["python"]}
        result = fn(profile, "sql")
        result["skills"].append("git")
        assert profile == {"skills": ["python"]}, "İç liste bağımsız değil"
    if number == 14:
        first = fn("a")
        second = fn("b")
        first["tags"].append("x")
        assert second["tags"] == [], "Varsayılan listeler paylaşılıyor"
    if number == 18:
        consumed = []

        def stream() -> Any:
            for value in range(8):
                consumed.append(value)
                if len(consumed) > 2:
                    raise AssertionError("İlk batch için gereğinden fazla eleman tüketildi")
                yield value

        batches = fn(stream(), 2)
        first = next(batches)
        assert first == [0, 1] and consumed == [0, 1]
        groups = list(fn(iter(range(5)), 2))
        groups[0].append(99)
        assert groups[1] == [2, 3], "Batch listeleri paylaşılıyor"


def assess_case(spec: dict[str, Any], source: str, item: dict[str, Any]) -> dict[str, Any]:
    module = types.ModuleType("_student_practice")
    sys.modules[module.__name__] = module
    captured = io.StringIO()
    given = copy.deepcopy(item["given"])
    before = copy.deepcopy(given)
    try:
        with contextlib.redirect_stdout(captured), contextlib.redirect_stderr(io.StringIO()):
            if spec["function"] is None:
                prefix, marker, answer = source.partition("# --- COZUM ---")
                if not marker:
                    answer, prefix = source, ""
                meaningful = [
                    line
                    for line in answer.splitlines()
                    if line.strip() and not line.lstrip().startswith("#")
                ]
                if not meaningful:
                    raise IncompleteError("Çözüm alanı boş")
                exec(compile(prefix, "<girdi>", "exec"), module.__dict__)
                module.__dict__.update(given)
                exec(compile(answer, "<cevap>", "exec"), module.__dict__)
                if item["expected"] is not None:
                    missing = set(item["expected"]) - module.__dict__.keys()
                    assert not missing, f"Eksik sonuç değişkenleri: {sorted(missing)}"
                    actual = {key: module.__dict__[key] for key in item["expected"]}
                else:
                    actual = None
            else:
                exec(compile(source, "<cevap>", "exec"), module.__dict__)
                fn = getattr(module, spec["function"])
                actual = call_special(spec["number"], fn, given)
                assert given == before, "Fonksiyon girdi verisini değiştirdi"
                invariant_checks(spec["number"], fn)
        if item["error"]:
            raise AssertionError(f"{item['error']} bekleniyordu; hata üretilmedi")
        if item["stdout"] is not None:
            compare(captured.getvalue(), item["stdout"])
        if item["expected"] is not None or spec["function"] is not None:
            compare(actual, item["expected"])
        return {"status": "passed", "detail": "Beklenen davranış doğrulandı"}
    except (NotImplementedError, IncompleteError) as error:
        return {"status": "incomplete", "detail": str(error)}
    except Exception as error:
        if item["error"] and type(error).__name__ == item["error"]:
            if spec["number"] == 11 and "dakika" not in str(error).casefold():
                return {"status": "failed", "detail": "Hata mesajında dakika bağlamı eksik"}
            return {"status": "passed", "detail": f"Beklenen {item['error']} üretildi"}
        return {"status": "failed", "detail": f"{type(error).__name__}: {error}"}
    finally:
        sys.modules.pop(module.__name__, None)


def evaluate(number: int, directory: Path) -> dict[str, Any]:
    spec = LESSONS[number]
    paths = list(directory.glob(f"{number:02d}_*_calisma_kagidi.ipynb"))
    if len(paths) != 1:
        return {"lesson": number, "results": [{"status": "incomplete", "detail": "Dosya yok"}]}
    notebook = json.loads(paths[0].read_text(encoding="utf-8"))
    answers = [
        cell
        for cell in notebook["cells"]
        if "independent-answer" in cell.get("metadata", {}).get("tags", [])
    ]
    if len(answers) != 1:
        return {
            "lesson": number,
            "results": [{"status": "incomplete", "detail": "Bağımsız cevap hücresi bulunamadı"}],
        }
    source = answers[0]["source"]
    if isinstance(source, list):
        source = "".join(source)
    results = [assess_case(spec, source, item) for item in spec["cases"]]
    return {"lesson": number, "results": results}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lesson", type=int, choices=range(len(LESSONS)))
    parser.add_argument("--all", action="store_true", help="Tüm bağımsız görevleri değerlendir")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--directory", type=Path, default=PRACTICE)
    parser.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.worker:
        if args.lesson is None:
            parser.error("--worker için --lesson gerekli")
        print(json.dumps(evaluate(args.lesson, args.directory), ensure_ascii=False))
        return 0
    if args.list:
        for spec in LESSONS:
            print(f"{spec['number']:02d} {spec['title']}")
        return 0
    if args.all == (args.lesson is not None):
        parser.error("--lesson N veya --all seçeneklerinden birini kullan")
    numbers = range(len(LESSONS)) if args.all else [args.lesson]
    all_passed = True
    for number in numbers:
        try:
            process = subprocess.run(
                [
                    sys.executable,
                    "-X",
                    "utf8",
                    str(Path(__file__).resolve()),
                    "--worker",
                    "--lesson",
                    str(number),
                    "--directory",
                    str(args.directory.resolve()),
                ],
                cwd=ROOT,
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=15,
                check=False,
            )
            if process.returncode:
                print(f"{number:02d} KONTROL HATASI: {process.stderr[-800:]}")
                all_passed = False
                continue
            report = json.loads(process.stdout)
            results = report["results"]
            counts = {
                status: sum(r["status"] == status for r in results)
                for status in ["passed", "failed", "incomplete"]
            }
            print(
                f"{number:02d}: {counts['passed']} geçti, {counts['failed']} düzeltme gerekiyor, "
                f"{counts['incomplete']} tamamlanmadı"
            )
            for index, result in enumerate(results, 1):
                if result["status"] != "passed":
                    print(f"  Durum {index}: {result['detail']}")
            all_passed &= counts["failed"] == counts["incomplete"] == 0
        except subprocess.TimeoutExpired:
            print(f"{number:02d}: 15 saniye sınırı aşıldı; döngünün bitişini kontrol et.")
            all_passed = False
    print("Bu sonuç seçili görevleri ölçer. Proje ve bağımsız tekrar teslimleri ayrıca tamamlanır.")
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
