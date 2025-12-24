def validate_side(side):
    return side.upper() in ["BUY", "SELL"]

def validate_order_type(order_type):
    return order_type.upper() in ["MARKET", "LIMIT", "STOP"]

def validate_quantity(qty):
    return qty > 0

def validate_price(price):
    return price > 0
