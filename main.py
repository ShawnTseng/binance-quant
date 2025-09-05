from binance_api.client import BinanceClient

def main():
    client = BinanceClient()

    # Get account info
    account_info = client.get_account_info()

    # Get latest BTC/USDT price
    btc_price = client.get_price("BTCUSDT")

if __name__ == "__main__":
    main()