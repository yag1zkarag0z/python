"""Ders 17 — Dataclass ve invariant için rehberli deney modeli."""

from dataclasses import dataclass, field

# -----------------------------------------------------------------------------
# BÖLÜM A — ÇÖZÜLMÜŞ ÖRNEK: Quiz sonuçları
# -----------------------------------------------------------------------------


@dataclass
class Quiz:
    title: str
    scores: dict[str, float] = field(default_factory=dict)

    def add_score(self, student: str, score: float) -> None:
        if not student.strip():
            raise ValueError("Öğrenci adı boş olamaz")
        if not 0 <= score <= 100:
            raise ValueError("Puan 0-100 arasında olmalıdır")
        self.scores[student.strip()] = score

    def best_score(self) -> tuple[str, float] | None:
        if not self.scores:
            return None
        return max(self.scores.items(), key=lambda item: item[1])


print("=== Çözülmüş örnek: Quiz ===")
quiz = Quiz("Python")
quiz.add_score("Ada", 90.0)
quiz.add_score("Can", 75.0)
print(quiz)
print("En iyi:", quiz.best_score())
assert quiz.best_score() == ("Ada", 90.0)

# -----------------------------------------------------------------------------
# BÖLÜM B — ANA GÖREV: Experiment dataclass
# -----------------------------------------------------------------------------


@dataclass
class Experiment:
    name: str
    model: str
    metrics: dict[str, float] = field(default_factory=dict)

    def add_metric(self, metric_name: str, value: float) -> None:
        """TODO 1: Boş adı ve negatif değeri reddet; metriği ekle/güncelle."""
        _ = metric_name, value

    def best_metric(self) -> tuple[str, float] | None:
        """TODO 2: Boşsa None, değilse değeri en yüksek (ad, değer) çiftini döndür."""
        return None


# TODO 3: İki instance oluştur; metrics dict'lerinin aynı nesne olmadığını göster.
# TODO 4: Normal ekleme, güncelleme, boş ad ve negatif değer durumlarını dene.
# TODO 5: Boş ve dolu experiment için best_metric sonucunu doğrula.

# İPUCU: max(self.metrics.items(), key=lambda item: item[1])
