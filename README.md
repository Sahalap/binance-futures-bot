# Binance Futures Testnet Trading Bot

A simplified Python command-line application to place Market and Limit orders on the Binance Futures Testnet (USDT-M).

## Features

- Place MARKET and LIMIT orders.
- Support for BUY and SELL sides.
- Input validation.
- Extensive error handling and logging.

## Prerequisites

- Python 3.x installed.
- A Binance Futures Testnet account with generated API keys.

## Setup Instructions

1. **Clone or Download the Repository:**
   Ensure you have the `trading_bot` directory on your local machine.

2. **Install Dependencies:**
   Navigate into the `trading_bot` directory and install the required Python packages (it is recommended to use a virtual environment).

   ```bash
   pip install -r requirements.txt
   ```

3. **Configure Environment Variables:**
   You must set your Binance Futures Testnet API Key and Secret as environment variables.

   **Windows (Command Prompt):**
   ```cmd
   set BINANCE_API_KEY=your_api_key_here
   set BINANCE_API_SECRET=your_api_secret_here
   ```

   **Windows (PowerShell):**
   ```powershell
   $env:BINANCE_API_KEY="your_api_key_here"
   $env:BINANCE_API_SECRET="your_api_secret_here"
   ```

   **Linux/macOS:**
   ```bash
   export BINANCE_API_KEY="your_api_key_here"
   export BINANCE_API_SECRET="your_api_secret_here"
   ```

## How to Run Examples

Use the `cli.py` script to run the bot. Ensure you are in the `trading_bot` directory.

### Placing a MARKET Order

To place a market order to buy 0.001 BTCUSDT:

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Placing a LIMIT Order

To place a limit order to sell 0.001 BTCUSDT at a price of 65000:

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 65000
```

### Display Help

To see all available options and arguments:

```bash
python cli.py --help
```

## Logs and Output

- **Console Output:** The application prints a summary of the request, response details, and success/failure messages to the console.
- **Log File (`trading_bot.log`):** Detailed logs, including timestamps, module names, and error traces, are appended to `trading_bot.log` in the current directory.

## Assumptions

- The `python-binance` library is used for API interactions as it provides a robust and standard wrapper around the Binance REST API.
- All trading is strictly on the Binance Futures Testnet (`testnet=True`).
- LIMIT orders are placed with a Time-in-Force of 'GTC' (Good Till Canceled).
