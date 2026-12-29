RATES = {
    "standard": 100,
    "priority": 150,
    "express": 200
}


def calculate_fee(service_type, quantity):
    if service_type not in RATES:
        raise ValueError("Invalid service type")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    return RATES[service_type] * quantity