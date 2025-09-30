# filename: crypto_price.py

import requests

def get_bitcoin_price():
    url = "https://api.coindesk.com/v1/bpi/currentprice.json"
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        price = data["bpi"]["USD"]["rate"]
        print(f"💰 Current Bitcoin Price: ${price}")
    else:
        print("Failed to fetch data.")

if __name__ == "__main__":
    get_bitcoin_price()
