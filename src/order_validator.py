# 1. Define the custom exception
class InvalidQuantityError(Exception):
    """Exception raised for errors in the input quantity."""
    pass

# 2. Define the validation function
def validate_quantity(quantity):
    if quantity <= 0:
        raise InvalidQuantityError(f"Quantity {quantity} is too low. Must be greater than 0.")
    
    if quantity > 1000:
        raise InvalidQuantityError(f"Quantity {quantity} exceeds the limit of 1000.")
    
    return "Valid quantity"

try:
    print(validate_quantity(500))   
    print(validate_quantity(-5))    
except InvalidQuantityError as e:
    print(f"Error caught: {e}")