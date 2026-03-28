# Binance Futures Testnet Trading Bot

## 1. Project Title
Binance Futures Testnet Trading Bot

## 2. Project Description
A Python 3 application designed to place orders securely on the Binance Futures Testnet (USDT-M). This project demonstrates a clean, modular structure, robust data validation, structured logging, and concise error handling, making it a reliable foundation for automated trading scripts or as a submission for a Python Developer internship.

## 3. Features
- Connects to Binance Futures Testnet natively.
- Supports sides: **BUY** and **SELL**.
- Supports order types: **MARKET**, **LIMIT**, and **STOP_LIMIT**.
- Robust input validation using CLI arguments.
- Comprehensive logging storing API requests, responses, and errors.
- Excellent error handling covering networking issues and API boundaries.

## 4. Tech Stack
- **Language**: Python 3.8+
- **Main Library**: `python-binance` (Official Python wrapper for the Binance API)
- **Utilities**: `logging`, `argparse`, `requests`

## 5. Project Structure
```text
trading_bot/
│
├── bot/
│   ├── __init__.py         # Package initialization
│   ├── client.py           # Wrapped binance client for futures testnet
│   ├── logging_config.py   # Configured structured logging
│   ├── orders.py           # Trading API implementation
│   └── validators.py       # Custom argument validation
│
├── logs/
│   └── bot.log             # Auto-generated project wide logs
│
├── cli.py                  # Entry point for executing the bot
├── requirements.txt        # Packaged dependencies
└── README.md               # Project documentation
```

## 6. Installation and Setup
1. **Clone or Extract** the project.
2. **Setup virtual environment (optional but recommended)**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```
3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Set Environment Variables**:
   You must set your API Key and API Secret as environment variables. Obtain them from Binance Futures Testnet.
   - For Linux/Mac:
     ```bash
     export BINANCE_API_KEY="your_testnet_api_key_here"
     export BINANCE_API_SECRET="your_testnet_api_secret_here"
     ```
   - For Windows (PowerShell):
     ```powershell
     $env:BINANCE_API_KEY="your_testnet_api_key_here"
     $env:BINANCE_API_SECRET="your_testnet_api_secret_here"
     ```

## 7. How to Run the Bot
You can run the application directly using Python. Navigate to the `trading_bot` folder and execute `cli.py` with required parameters. Pass `--help` to view all accepted arguments.

```bash
python cli.py --help
```

## 8. CLI Command Examples

**Market Order**:
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

**Limit Order**:
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 30000
```

**Stop-Limit Order**:
```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.001 --price 30000 --stopPrice 29500
```

## 9. Example Output
```text
========================================
ORDER REQUEST SUMMARY
Symbol:     BTCUSDT
Side:       SELL
Type:       LIMIT
Quantity:   0.001
Price:      30000.0
========================================

SUCCESS: Order Placed Successfully!
Order ID:     3432924298
Status:       NEW
Executed Qty: 0
Avg Price:    0.0
```

## 10. Logging Information
Structured logs are crucial for trading bots. All application activity is recorded in `logs/bot.log`. 
- **Info** events: Successful orders and parameter requests.
- **Debug** events: API parameter formatting tests.
- **Error** events: Network exceptions, Binance API validation/rejection codes, and structural errors.

## 11. Error Handling
The script exits properly based on the context:
- **Parameter errors**: Triggers immediately on missing or flawed logic (like negative quantities).
- **API Exceptions**: Catches generic and status-code based rejections (e.g. `Insufficient Margin` or `Invalid API Key`).
- **Network Failures**: Ensures poor connectivity returns an actionable print message rather than blowing up with stack traces natively.

## 12. Future Improvements
- Add support for real mode trading via a `--live` flag.
- Improve trailing stops features.
- Provide a persistent SQLite store for order history indexing rather than relying strictly on the log output.
- Support websockets for dynamic position visualization.
