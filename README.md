# Binance Futures Testnet Trading Bot

## Overview

A Python-based CLI trading bot that places Market and Limit orders on Binance Futures Testnet (USDT-M). The application includes input validation, logging, and error handling.

## Features

* Place MARKET orders
* Place LIMIT orders
* Support BUY and SELL sides
* Command-line interface using argparse
* Input validation
* Logging of requests, responses, and errors
* Binance Futures Testnet integration

## Project Structure

trading_bot/

* bot/

  * client.py
  * orders.py
  * validators.py
  * logging_config.py
* logs/
* cli.py
* requirements.txt
* README.md
* .env

## Setup

1. Clone the repository.

2. Create a virtual environment:

python -m venv venv

3. Activate the virtual environment.

Windows:

venv\Scripts\Activate.ps1

4. Install dependencies:

pip install -r requirements.txt

5. Create a .env file:

API_KEY=your_api_key

API_SECRET=your_api_secret

## Usage

### MARKET Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

### LIMIT Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 200000

## Logging

Logs are stored in:

logs/trading.log

The log file records:

* Order requests
* Order responses
* Errors

## Assumptions

* Binance Futures Testnet account is active.
* API credentials are stored in a .env file.
* The application is intended for Binance Futures Testnet only.

## Sample Results

Successfully tested:

* BUY MARKET order
* SELL LIMIT order

Both orders returned valid Binance Testnet order IDs and statuses.
