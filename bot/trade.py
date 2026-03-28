import requests
import time

count = 0

while True:
    url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
    data = requests.get(url).json()

    print("Bitcoin Price:", data["price"])

    time.sleep(5)

    count += 1
    if count == 5:
        break
   