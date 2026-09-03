import pytest

from ai_roadmap import calculate_token_cost


def test_calculate_token_cost_combines_input_and_output_costs() -> None:
    cost = calculate_token_cost(
        input_tokens=500_000,
        output_tokens=250_000,
        input_price_per_million=2.0,
        output_price_per_million=8.0,
    )

    assert cost == pytest.approx(3.0)


def test_calculate_token_cost_rejects_negative_values() -> None:
    with pytest.raises(ValueError, match="negatif olamaz"):
        calculate_token_cost(-1, 0, 2.0, 8.0)

