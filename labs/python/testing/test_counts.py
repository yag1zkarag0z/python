import json
import logging

import pytest
from counts import save_count, validate_count


@pytest.mark.parametrize("value", [0, 3, 100])
def test_valid(value):
    assert validate_count(value) == value


@pytest.mark.parametrize("value", [-1, True, "3", None])
def test_invalid(value):
    with pytest.raises(ValueError, match="count"):
        validate_count(value)


@pytest.fixture
def report_path(tmp_path):
    return tmp_path / "report.json"


def test_file_and_log(report_path, caplog):
    with caplog.at_level(logging.INFO, logger="counts"):
        save_count(report_path, 5)
    assert json.loads(report_path.read_text(encoding="utf-8")) == {"count": 5}
    assert "count_saved" in caplog.text


def test_invalid_does_not_write(report_path):
    with pytest.raises(ValueError):
        save_count(report_path, True)
    assert not report_path.exists()
