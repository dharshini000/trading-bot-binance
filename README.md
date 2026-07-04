<<<<<<< HEAD
# Trading Bot – Python Developer Task

## Objective
A simplified trading bot built using Python that simulates Binance Futures Testnet order placement using a command-line interface.

## Requirements
- Python 3.x

## Features
- Place MARKET orders
- Place LIMIT orders
- Supports BUY and SELL orders
- CLI input using argparse
- Input validation
- Logging of requests, responses, and errors
- Exception handling

## Project Structure
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── validators.py
│   └── logging_config.py
│
├── cli.py
├── requirements.txt
├── README.md
└── trading_bot.log

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Examples

### MARKET Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 115000
```

## Logging
Logs are stored in:

trading_bot.log

Contains:
- Order requests
- Order responses
- Error logs

## Assumptions
Due to Binance Futures Testnet API access restrictions during testing, mocked API responses were used while preserving the complete trading bot architecture, validation, logging, and CLI workflow.
