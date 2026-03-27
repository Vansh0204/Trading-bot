# Binance Futures Trading Bot (Simplified)

A Python-based CLI application to place Market and Limit orders on the Binance Futures Testnet (USDT-M).

## Features
- Place **MARKET** and **LIMIT** orders.
- Supports both **BUY** and **SELL** sides.
- Input validation for symbols, quantities, and prices.
- Structured logging of all API requests and responses to `trading_bot.log`.
- Robust error handling for network and API issues.

## Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher.
- Binance Futures Testnet API credentials. Get them from [Binance Futures Testnet](https://testnet.binancefuture.com/).

### 2. Installation
Clone the repository and install dependencies:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
pip install -r requirements.txt
```

### 3. Configuration
Create a `.env` file in the root directory and add your API credentials (see `.env.example`):
```env
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```

## How to Run

### Place a Market Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Place a Limit Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
```

*Note: If you don't provide options, the CLI will prompt you for them.*

## Project Structure
```text
trading_bot/
  bot/
    client.py        # Binance API wrapper
    orders.py        # Order execution logic
    validators.py    # Input validation
    logging_config.py # Logging setup
  cli.py             # CLI entry point
  tests/             # Unit tests
  trading_bot.log    # Application logs
  README.md
  requirements.txt
```

## Assumptions
- The bot is designed specifically for the **Binance Futures Testnet**.
- `GTC` (Good Till Cancelled) is used as the default `timeInForce` for Limit orders.
- Users have sufficient margin in their Testnet account.

## Verification
Run unit tests to verify logic without API keys:
```bash
python3 -m unittest tests/test_orders.py
```
