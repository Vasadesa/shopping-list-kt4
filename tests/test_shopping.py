from copy import deepcopy

import pytest

from shopping import create_item, filter_by_store, set_in_cart


@pytest.fixture
def purchases():
    return [
        {"id": 2, "name": "Хлеб", "store": "Магнит", "status": "Нужно купить"},
        {"id": 5, "name": "Сок", "store": "Лента", "status": "Нужно купить"},
    ]


def test_create_first_item():
    result = create_item([], " Хлеб ", " Магнит ")
    assert result == [
        {"id": 1, "name": "Хлеб", "store": "Магнит", "status": "Нужно купить"}
    ]


def test_create_item_after_gap(purchases):
    before = deepcopy(purchases)
    result = create_item(purchases, "Чай", "Лента")
    assert result[:-1] == before
    assert result[-1]["id"] == 6


@pytest.mark.parametrize(("name", "store", "message"), [
    ("   ", "Лента", "Введите название товара"),
    (None, "Лента", "Введите название товара"),
    ("Чай", "", "Введите название магазина"),
    ("Чай", None, "Введите название магазина"),
])
def test_create_item_with_missing_field(purchases, name, store, message):
    before = deepcopy(purchases)
    with pytest.raises(ValueError, match=message):
        create_item(purchases, name, store)
    assert purchases == before


def test_set_in_cart(purchases):
    assert set_in_cart(purchases, 5) is True
    assert purchases[1]["status"] == "В корзине"
    assert purchases[0]["status"] == "Нужно купить"


def test_set_in_cart_unknown_id(purchases):
    before = deepcopy(purchases)
    assert set_in_cart(purchases, 99) is False
    assert purchases == before


def test_filter_by_store(purchases):
    create_item(purchases, "Сыр", "Магнит")
    before = deepcopy(purchases)
    assert filter_by_store(purchases, "магнит") == [before[0], before[2]]
    assert purchases == before


def test_filter_without_matches(purchases):
    assert filter_by_store(purchases, "Пятёрочка") == []
