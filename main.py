from client import BinanceClient
from orders import OrderManager
from validation import *

def main():
    print("\n=== Binance Futures Testnet Trading Bot ===\n")

    symbol = input("Enter Symbol (e.g., BTCUSDT): ").upper()
    side = input("Buy or Sell: ").upper()
    order_type = input("Order Type (MARKET / LIMIT / STOP): ").upper()
    quantity = float(input("Quantity: "))

    if not validate_side(side) or not validate_order_type(order_type) or not validate_quantity(quantity):
        print("❌ Invalid input")
        return

    client = BinanceClient().client
    manager = OrderManager(client)

    if order_type == "MARKET":
        result = manager.market_order(symbol, side, quantity)

    elif order_type == "LIMIT":
        price = float(input("Limit Price: "))
        if not validate_price(price):
            print("❌ Invalid price")
            return
        result = manager.limit_order(symbol, side, quantity, price)

    elif order_type == "STOP":
        stop_price = float(input("Stop Price: "))
        price = float(input("Limit Price: "))
        result = manager.stop_limit_order(symbol, side, quantity, stop_price, price)

    print("\n📄 Order Response:")
    print(result)

if __name__ == "__main__":
    main()
