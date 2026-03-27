# 🚀 Crypto Price Tracker (Python)

A simple command-line Python application that fetches real-time cryptocurrency prices using the CoinGecko API, with a caching system to reduce unnecessary API calls.

---

## 📌 Features

* Fetches live prices of:

  * Bitcoin (BTC)
  * Ethereum (ETH)
  * Solana (SOL)
* Uses **API (CoinGecko)**
* Implements **local caching (5 minutes)**
* Clean and user-friendly CLI interface
* Error handling included

---

## 🛠️ Tech Stack

* Python 3
* `requests` library
* JSON for caching

---

## 📦 Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/crypto-price-tracker.git
cd crypto-price-tracker
```

2. Install dependencies:

```bash
pip install requests
```

---

## ▶️ Usage

Run the script:

```bash
python main.py
```

---

## 🧠 How It Works

1. Checks if cached data exists (valid for 5 minutes)
2. If yes → loads from cache
3. If no → fetches from API
4. Displays formatted output in terminal

---

## 📁 Project Structure

```
crypto-price-tracker/
│
├── main.py
├── crypto_cache.json
└── README.md
```

---

## ⚡ Future Improvements

* Add more cryptocurrencies
* Add currency conversion (PKR, EUR, etc.)
* GUI version (Tkinter / Web App)
* Price alerts system

---

## 🤝 Contributing

Pull requests are welcome. For major changes, open an issue first.

---

## 📜 License

This project is open-source and free to use.
