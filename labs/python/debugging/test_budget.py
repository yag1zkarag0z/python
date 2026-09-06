"""Başlangıçta başarısız olması beklenen laboratuvar testleri."""

import pytest
from broken_budget import used_percent


@pytest.mark.parametrize(
    ("budget", "spent", "expected"), [(2000, 900, 45), (100, 0, 0), (100, 100, 100)]
)
def test_used_percent(budget, spent, expected):
    assert used_percent(budget, spent) == pytest.approx(expected)
