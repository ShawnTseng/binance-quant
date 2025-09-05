from binance.client import Client
from config import API_KEY, API_SECRET

class BinanceClient:
    def __init__(self):
        # Initialize the Binance client
        self.client = Client(API_KEY,   API_SECRET)
    
    def get_account_info(self):
        """Get account information"""
        info = self.client.get_account()
        print("=== Account Info ===")
        print(info)
        return info
    
    def get_price(self, symbol: str):
        """Get the latest price for a specific trading pair"""
        price = self.client.get_symbol_ticker(symbol=symbol)
        print(f"=== Price for {symbol} ===")
        print(price)
        return price
