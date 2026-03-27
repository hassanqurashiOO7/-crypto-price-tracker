import requests
import os
import json
import time
from datetime import datetime

# ─── Setup ───────────────────────────────
BASE_DIR = os.path.dirname(__file__)
CACHE_FILE = os.path.join(BASE_DIR, 'Crypto_cache.json')

# ─── Save Cache ──────────────────────────
def save_cache(data):
    try:
        with open(CACHE_FILE, 'w') as f:
            json.dump({
                'data': data,
                'timestamp': time.time()
            }, f)
    except Exception:
        pass

# ─── Load Cache ──────────────────────────
def load_cache():
    if not os.path.exists(CACHE_FILE):
        return None

    try:
        with open(CACHE_FILE, 'r') as f:
            cache = json.load(f)

        # Check if cache is still valid (5 minutes)
        if time.time() - cache['timestamp'] < 300:
            return cache['data']
    except Exception:
        pass

    return None

# ─── Fetch Prices ────────────────────────
def get_crypto_prices():
    cached_data = load_cache()

    if cached_data:
        print("Using cached data...")
        return cached_data

    try:
        response = requests.get(
            "https://api.coingecko.com/api/v3/simple/price"
            "?ids=bitcoin,ethereum,solana"
            "&vs_currencies=usd",
            timeout=10
        )

        data = response.json()

        prices = {
            "BTC": data["bitcoin"]["usd"],
            "ETH": data["ethereum"]["usd"],
            "SOL": data["solana"]["usd"]
        }

        save_cache(prices)
        print("Fetched from API...")
        return prices

    except Exception as e:
        print(f"Error fetching data: {e}")
        return None

# ─── Display ─────────────────────────────
def display_prices():
    prices = get_crypto_prices()

    if not prices:
        print("No data available.")
        return

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\n" + "-" * 35)
    print(f"Crypto Prices (USD) - {now}")
    print("-" * 35)

    for coin, value in prices.items():
        print(f"{coin}: ${value}")

    print("-" * 35)

# ─── MAIN MENU ───────────────────────────────────────
def main():
    print("\n🚀 Crypto Price Tracker")
    while True:
        print("\n1. Show Live Prices")
        print("2. Exit")
        choice = input("\nChoose (1 or 2): ").strip()
 
        if choice == "1":
            display_prices()
        elif choice == "2":
            print("\n👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice! Enter 1 or 2.")
 
# ─── START ───────────────────────────────────────────
if __name__ == "__main__":
    main()