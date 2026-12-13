def create_item(items, name, store) -> list:
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Введите название товара")
    if not isinstance(store, str) or not store.strip():
        raise ValueError("Введите название магазина")

    next_id = max((item["id"] for item in items), default=0) + 1
    items.append({
        "id": next_id,
        "name": name.strip(),
        "store": store.strip(),
        "status": "Нужно купить",
    })
    return items


def set_in_cart(items, item_id) -> bool:
    for item in items:
        if item["id"] == item_id:
            item["status"] = "В корзине"
            return True
    return False


def filter_by_store(items, store) -> list:
    store = store.strip().casefold()
    return [item for item in items if item["store"].casefold() == store]
