orders = [
    {"order_id": 1, "product": "Book", "price": 20},
    {"order_id": 2, "product": "", "price": 15},
    {"order_id": 3, "product": "Pen", "price": -5},
    {"order_id": None, "product": "Notebook", "price": 25}
]

def validate_orders(data):
    invalid_records = []

    for order in data:
        errors = []
        
        # 1. Check order_id
        if order.get("order_id") is None:
            errors.append("order_id must not be None")
            
        # 2. Check product (empty string or whitespace)
        if not str(order.get("product")).strip():
            errors.append("product must not be empty")
            
        # 3. Check price
        if order.get("price", 0) <= 0:
            errors.append("price must be positive")

        # If any errors found, add to invalid list
        if errors:
            invalid_records.append({
                "record": order,
                "reasons": errors
            })

    return invalid_records

results = validate_orders(orders)

import json
print(json.dumps(results, indent=2))