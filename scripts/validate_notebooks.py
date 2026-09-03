"""Notebook JSON yapısını ve tüm kod hücrelerini temiz namespace içinde doğrular."""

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


def validate(path: Path) -> tuple[int, int]:
    notebook: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    if notebook.get("nbformat") != 4:
        raise ValueError(f"{path.name}: nbformat 4 değil")

    module_name = f"_validated_notebook_{path.stem}"
    module = types.ModuleType(module_name)
    namespace = module.__dict__
    sys.modules[module_name] = module
    code_count = 0
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            for index, cell in enumerate(notebook.get("cells", []), start=1):
                if cell.get("cell_type") != "code":
                    continue
                source = "".join(cell.get("source", []))
                compiled = compile(source, f"{path.name}:cell-{index}", "exec")
                exec(compiled, namespace)
                code_count += 1
    finally:
        sys.modules.pop(module_name, None)
    return len(notebook["cells"]), code_count


def main() -> None:
    paths = sorted(NOTEBOOK_DIR.glob("*.ipynb"))
    if not paths:
        raise SystemExit("Doğrulanacak notebook bulunamadı.")

    for path in paths:
        cell_count, code_count = validate(path)
        print(f"OK {path.name}: {cell_count} hücre, {code_count} kod")

    print(f"Toplam {len(paths)} notebook başarıyla doğrulandı.")


if __name__ == "__main__":
    main()
