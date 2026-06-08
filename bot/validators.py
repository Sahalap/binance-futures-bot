def validate_symbol(symbol: str) -> str:
    symbol = symbol.upper()
    if not symbol.isalnum():
        raise ValueError(f"Invalid symbol format: {symbol}. Must be alphanumeric.")
    return symbol

def validate_side(side: str) -> str:
    side = side.upper()
    if side not in ["BUY", "SELL"]:
        raise ValueError(f"Invalid side: {side}. Must be 'BUY' or 'SELL'.")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.upper()
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError(f"Invalid order type: {order_type}. Must be 'MARKET' or 'LIMIT'.")
    return order_type

def validate_quantity(quantity: str) -> float:
    try:
        q = float(quantity)
        if q <= 0:
            raise ValueError()
        return q
    except ValueError:
        raise ValueError(f"Invalid quantity: {quantity}. Must be a positive number.")

def validate_price(price: str, order_type: str) -> float:
    if order_type.upper() == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        try:
            p = float(price)
            if p <= 0:
                raise ValueError()
            return p
        except ValueError:
            raise ValueError(f"Invalid price: {price}. Must be a positive number.")
    return None
