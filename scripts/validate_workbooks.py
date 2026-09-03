"""Çalışma kağıdı notebook'larının yapısını ve güvenli örnek hücrelerini doğrula."""

from __future__ import annotations

import contextlib
import io
import json
import sys
import types
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_DIR = ROOT / "notebooks" / "01_python"


def cell_source(cell: dict[str, Any]) -> str:
    """String veya satır listesi biçimindeki hücre kaynağını tek string yap."""
    source = cell.get("source", "")
    if isinstance(source, list):
        return "".join(source)
    if isinstance(source, str):
        return source
    raise TypeError("Hücre kaynağı string veya string listesi olmalıdır.")


def should_execute(source: str) -> bool:
    """Etkileşimli ve öğrenciye bırakılmış hücreleri çalıştırma."""
    return "input(" not in source and "# TODO" not in source


def validate_workbook(path: Path) -> tuple[int, int, int]:
    """Notebook'u derle ve güvenli örnek hücrelerini temiz namespace içinde çalıştır."""
    notebook: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    if notebook.get("nbformat") != 4:
        raise ValueError(f"{path.name}: nbformat 4 değil")

    cells = notebook.get("cells")
    if not isinstance(cells, list):
        raise TypeError(f"{path.name}: cells listesi yok")

    module_name = f"_validated_workbook_{path.stem}"
    module = types.ModuleType(module_name)
    sys.modules[module_name] = module
    code_count = 0
    executed_count = 0

    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            for index, cell in enumerate(cells, start=1):
                if not isinstance(cell, dict) or cell.get("cell_type") != "code":
                    continue

                source = cell_source(cell)
                compiled = compile(source, f"{path.name}:cell-{index}", "exec")
                code_count += 1

                if should_execute(source):
                    exec(compiled, module.__dict__)
                    executed_count += 1
    finally:
        sys.modules.pop(module_name, None)

    return len(cells), code_count, executed_count


def main() -> None:
    """Bütün çalışma kağıtlarını doğrula ve kısa rapor yazdır."""
    paths = sorted(NOTEBOOK_DIR.glob("*_calisma_kagidi.ipynb"))
    if not paths:
        raise SystemExit("Doğrulanacak çalışma kağıdı bulunamadı.")

    total_executed = 0
    for path in paths:
        cell_count, code_count, executed_count = validate_workbook(path)
        total_executed += executed_count
        print(
            f"OK {path.name}: {cell_count} hücre, {code_count} kod, "
            f"{executed_count} güvenli örnek çalıştırıldı"
        )

    print(f"Toplam {len(paths)} çalışma kağıdı ve {total_executed} örnek doğrulandı.")


if __name__ == "__main__":
    main()
