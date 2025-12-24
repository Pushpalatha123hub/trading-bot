import logging
from binance.enums import *
from binance.exceptions import BinanceAPIException

class OrderManager:
    def __init__(self, client):
        self.client = client

    def market_order(self, symbol, side, quantity):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=FUTURE_ORDER_TYPE_MARKET,
                quantity=quantity
            )
            logging.info(order)
            return order
        except BinanceAPIException as e:
            logging.error(e)
            return str(e)

    def limit_order(self, symbol, side, quantity, price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=FUTURE_ORDER_TYPE_LIMIT,
                quantity=quantity,
                price=price,
                timeInForce=TIME_IN_FORCE_GTC
            )
            logging.info(order)
            return order
        except BinanceAPIException as e:
            logging.error(e)
            return str(e)

    def stop_limit_order(self, symbol, side, quantity, stop_price, price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=FUTURE_ORDER_TYPE_STOP,
                quantity=quantity,
                stopPrice=stop_price,
                price=price,
                timeInForce=TIME_IN_FORCE_GTC
            )
            logging.info(order)
            return order
        except BinanceAPIException as e:
            logging.error(e)
            return str(e)
