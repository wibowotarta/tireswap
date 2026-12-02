# === Stage 37: Взвешенный рейтинг ===
# Project: TireSwap
from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class TireKitRating:
    """Configurable weights for weighted rating of a tire kit."""

    title_score_weight: float = 0.20
    size_score_weight: float = 0.25
    season_score_weight: float = 0.30
    mileage_score_weight: float = 0.25

    def weights(self) -> Dict[str, float]:
        """Return the configured weights as a mapping."""

        return {
            "title": self.title_score_weight,
            "size": self.size_score_weight,
            "season": self.season_score_weight,
            "mileage": self.mileage_score_weight,
        }

    def normalized_weights(self) -> Dict[str, float]:
        """Return weights normalized so their sum equals one."""

        total = sum(self.weights().values())
        if total <= 0:
            raise ValueError("Weights must sum to a positive number")
        return {key: value / total for key, value in self.weights().items()}


@dataclass
class ComponentScore:
    """A single component with its raw value and its weight."""

    name: str
    value: float
    weight: float


def component_scores(
    title: float,
    size: float,
    season: float,
    mileage: float,
    weights: Dict[str, float],
) -> List[ComponentScore]:
    """Build component scores from raw values and weights."""

    return [
        ComponentScore("title", title, weights.get("title", 0.0)),
        ComponentScore("size", size, weights.get("size", 0.0)),
        ComponentScore("season", season, weights.get("season", 0.0)),
        ComponentScore("mileage", mileage, weights.get("mileage", 0.0)),
    ]


def weighted_rating(
    scores: List[ComponentScore],
    weights: Dict[str, float],
) -> float:
    """Compute the weighted rating as the sum of value times weight."""

    total = sum(score.value * score.weight for score in scores)
    weight_sum = sum(score.weight for score in scores)
    if weight_sum == 0:
        return 0.0
    return total / weight_sum


def rate_tire_kit(
    title: float,
    size: float,
    season: float,
    mileage: float,
    weights: TireKitRating,
) -> float:
    """Rate a tire kit using the provided rating configuration."""

    normalized = weights.normalized_weights()
    scores = component_scores(title, size, season, mileage, normalized)
    return weighted_rating(scores, normalized)


def top_kit(kits: List[TireKitRating], weights: TireKitRating) -> TireKitRating:
    """Return the kit with the highest weighted rating."""

    return max(kits, key=lambda kit: rate_tire_kit(1.0, 1.0, 1.0, 0.0, kit))
