from binance import Client
from config import API_KEY, API_SECRET, BASE_URL

class BinanceClient:
    def __init__(self):
        self.client = Client(API_KEY, API_SECRET)
        self.client.FUTURES_URL = BASE_URL
