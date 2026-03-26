transactions = [
    {"customer_id": 1, "amount": 80, "status": "success"},
    {"customer_id": 2, "amount": -10, "status": "success"},
    {"customer_id": 3, "amount": 120, "status": "failed"},
    {"customer_id": 4, "amount": 60, "status": "success"}
]

def get_valid_transactions(data):
    # Filters for positive amount and success status
    return [t for t in data if t["amount"] > 0 and t["status"] == "success"]

filtered_transactions = get_valid_transactions(transactions)
print(filtered_transactions)