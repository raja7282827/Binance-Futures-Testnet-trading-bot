# Simplified Trading Bot - Binance Futures Testnet

A small Python CLI application to place MARKET and LIMIT orders on Binance USDT-M Futures Testnet.

## Features

- Places MARKET and LIMIT orders
- Supports BUY and SELL sides
- CLI input validation using argparse
- Clean separation of client, order service, validation and logging
- Logs API requests, responses and errors into `logs/bot.log`
- Handles invalid input, Binance API errors and network failures

## Project Structure

```text
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
├── logs/
├── cli.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup Steps

### 1. Create and activate virtual environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create Binance Futures Testnet API credentials

- Register/login to Binance Futures Testnet.
- Generate API key and secret.
- This project uses the testnet base URL:

```text
https://testnet.binancefuture.com
```

### 4. Create `.env` file

Copy `.env.example` to `.env`:

```bash
copy .env.example .env
```

For Mac/Linux:

```bash
cp .env.example .env
```

Then add your testnet API credentials:

```env
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_secret_key_here
BINANCE_BASE_URL=https://testnet.binancefuture.com
```

## How to Run

### MARKET order example

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT order example

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

## Output

The CLI prints:

- Order request summary
- Order response details
- `orderId`
- `status`
- `executedQty`
- `avgPrice`, if available
- Success/failure message

## Logging

Logs are saved in:

```text
logs/bot.log
```

The log file contains:

- API request details
- API response body
- Order success details
- Validation/API/network errors

## Assumptions

- The user already has Binance Futures Testnet API credentials.
- This bot is only for Binance Futures Testnet, not real-money trading.
- LIMIT orders use `GTC` time-in-force.
- Only USDT-M symbols such as `BTCUSDT` are expected.

## Important Security Note

Never upload your `.env` file to GitHub. Keep API keys private.
