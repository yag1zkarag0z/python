"""Tip, runtime doğrulama ve logging için öğretici örnek."""

import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


def validate_count(value: object) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError("count negatif olmayan int olmalı")
    return value


def save_count(path: Path, value: object) -> None:
    count = validate_count(value)
    path.write_text(json.dumps({"count": count}, allow_nan=False), encoding="utf-8")
    logger.info("count_saved count=%d", count)
