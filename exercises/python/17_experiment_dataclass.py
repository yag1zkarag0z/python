"""Ders 17: Deney sonuçlarını temsil eden dataclass.

Experiment alanları: name, model ve metrics. Her instance bağımsız metrics dict'i almalı.
`add_metric` boş isim ve negatif değerleri reddetmeli. `best_metric` veri yoksa None döndürmeli.
"""

from dataclasses import dataclass, field


@dataclass
class Experiment:
    name: str
    model: str
    metrics: dict[str, float] = field(default_factory=dict)

    def add_metric(self, metric_name: str, value: float) -> None:
        # TODO
        _ = metric_name, value

    def best_metric(self) -> tuple[str, float] | None:
        # TODO
        return None


# TODO: İki bağımsız instance ve normal/hata durumlarıyla dene.

