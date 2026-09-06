"""Etiketli öğretici örnekleri temiz, süre sınırlı süreçlerde doğrula."""

from __future__ import annotations

import argparse
import ast
import asyncio
import contextlib
import inspect
import io
import json
import os
import subprocess
import sys
import types
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_DIR = ROOT / "notebooks/01_python"
ROLES = {"example", "student-answer", "interactive", "expected-error"}


def cell_source(cell: dict[str, Any]) -> str:
    value = cell.get("source", "")
    if isinstance(value, list) and all(isinstance(line, str) for line in value):
        return "".join(value)
    if isinstance(value, str):
        return value
    raise TypeError("Hücre kaynağı string veya string listesi olmalı")


def validate(path: Path) -> dict[str, Any]:
    """Yalnız örnekleri yürüt; öğrenci cevaplarını başarı sayma."""
    notebook = json.loads(path.read_text(encoding="utf-8"))
    if notebook.get("nbformat") != 4 or not isinstance(notebook.get("cells"), list):
        raise ValueError("Geçerli nbformat 4 hücre listesi gerekli")
    module = types.ModuleType("_validated_lesson")
    sys.modules[module.__name__] = module
    counts = {"executed": 0, "student_answers": 0, "interactive": 0, "expected_errors": 0}
    previous_cwd = Path.cwd()
    try:
        with (
            TemporaryDirectory(prefix="python_lesson_") as scratch,
            contextlib.chdir(scratch),
            contextlib.redirect_stdout(io.StringIO()),
            contextlib.redirect_stderr(io.StringIO()),
        ):
            for index, cell in enumerate(notebook["cells"], 1):
                if cell.get("cell_type") != "code":
                    continue
                tags = set(cell.get("metadata", {}).get("tags", []))
                if not tags.intersection(ROLES):
                    raise ValueError(f"Hücre {index}: örnek/yanıt rolü eksik")
                if "student-answer" in tags:
                    counts["student_answers"] += 1
                    continue
                if "interactive" in tags:
                    counts["interactive"] += 1
                    continue
                expected = cell.get("metadata", {}).get("expected_exception")
                if "expected-error" in tags and not expected:
                    raise ValueError(f"Hücre {index}: beklenen hata türü eksik")
                try:
                    compiled = compile(
                        cell_source(cell),
                        f"{path.name}:cell-{index}",
                        "exec",
                        flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT,
                    )
                    result = eval(compiled, module.__dict__)
                    if inspect.isawaitable(result):
                        asyncio.run(result)
                except Exception as error:
                    if "expected-error" in tags and type(error).__name__ == expected:
                        counts["expected_errors"] += 1
                    else:
                        raise RuntimeError(
                            f"{path.name} hücre {index}: {type(error).__name__}: {error}"
                        ) from error
                else:
                    if "expected-error" in tags:
                        raise AssertionError(f"Hücre {index}: {expected} oluşmadı")
                    counts["executed"] += 1
    finally:
        os.chdir(previous_cwd)
        sys.modules.pop(module.__name__, None)
    return {"name": path.name, **counts}


def main(*, workbooks_only: bool = False) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lesson", type=int, choices=range(21))
    parser.add_argument("--worker", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.worker:
        print(json.dumps(validate(args.worker.resolve()), ensure_ascii=False))
        return 0
    paths = sorted(NOTEBOOK_DIR.glob("*.ipynb"))
    if workbooks_only:
        paths = [p for p in paths if p.stem.endswith("_calisma_kagidi") or int(p.name[:2]) >= 21]
    if args.lesson is not None:
        paths = [p for p in paths if p.name.startswith(f"{args.lesson:02d}_")]
    if not paths:
        parser.error("Seçilen ders için notebook yok")
    failures = 0
    total_executed = total_pending = 0
    for path in paths:
        try:
            process = subprocess.run(
                [
                    sys.executable,
                    "-X",
                    "utf8",
                    str(Path(__file__).resolve()),
                    "--worker",
                    str(path),
                ],
                cwd=ROOT,
                text=True,
                encoding="utf-8",
                capture_output=True,
                timeout=20,
                check=False,
            )
            if process.returncode:
                failures += 1
                print(f"HATA {path.name}: {process.stderr[-1600:]}")
                continue
            report = json.loads(process.stdout)
            pending = report["student_answers"] + report["interactive"]
            total_executed += report["executed"] + report["expected_errors"]
            total_pending += pending
            print(
                f"ÖRNEK OK {path.name}: {report['executed']} örnek, "
                f"{report['expected_errors']} beklenen hata; {pending} yanıt/etkileşimli atlandı"
            )
        except subprocess.TimeoutExpired:
            failures += 1
            print(f"HATA {path.name}: 20 saniye sınırı aşıldı")
    print(
        f"{len(paths)} notebook; {total_executed} örnek kontrolü; {failures} hata. "
        f"{total_pending} yanıt/etkileşimli hücre DEĞERLENDİRİLMEDİ."
    )
    print("Öğrenci görevi için: python scripts/check_lesson.py --lesson N")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
