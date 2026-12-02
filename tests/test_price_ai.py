import pytest

from src.price import calc_discount, total_of


@pytest.mark.parametrize(
    ("condition", "rate"),
    [("全新", 0.9), ("九成新", 0.8), ("八成新", 0.7)],
)
@pytest.mark.parametrize("level", range(4))
def test_calc_discount_applies_condition_and_membership_discounts(condition, rate, level):
    expected = round(100 * rate * (1 - level * 0.05), 2)

    assert calc_discount(100, condition, level) == expected


def test_calc_discount_enforces_minimum_price():
    assert calc_discount(1, "八成新", 3) == 1.0


@pytest.mark.parametrize(
    ("price", "condition", "level"),
    [
        (0, "全新", 0),
        (-10, "全新", 0),
        ("100", "全新", 0),
        (True, "全新", 0),
        (100, "未知成色", 0),
        (100, "全新", -1),
        (100, "全新", 4),
        (100, "全新", 1.5),
        (100, "全新", True),
    ],
)
def test_calc_discount_rejects_invalid_input(price, condition, level):
    with pytest.raises(ValueError):
        calc_discount(price, condition, level)


def test_total_of_returns_zero_for_empty_cart():
    assert total_of([]) == 0.0


def test_total_of_sums_discounted_prices():
    cart = [
        {"price": 100, "condition": "全新"},
        {"price": 50, "condition": "九成新"},
    ]

    assert total_of(cart, level=2) == 117.0  # 人工修正：81.0 + 36.0