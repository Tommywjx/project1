from crypto_utils import get_bitcoin_price

def main():
    try:
        price = get_bitcoin_price()
        print(f"💰 Current Bitcoin Price: ${price}")
    except Exception as e:
        print("Error:", e) #epvuiobdoivwevhehviswieib

if __name__ == "__main__":
    main()
