RATES = {
    "standard": 100,
    "priority": 150,
    "express": 200
}


def calculate_fee(kind: str, quantity: int) -> int:
    if kind not in RATES:
        raise ValueError("Invalid service type")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    return RATES[kind] * quantity
