# Automated Trading Bot - TradingView + Python

A fully automated trading bot that uses TradingView Pine Script signals to execute demo trades via webhooks.

## Project Structure
```
├── pine_script/
│   └── trading_strategy.txt     # Pine Script strategy
├── python_bot/
│   ├── webhook_server.py        # Flask webhook server
│   ├── exchange_client.py       # Binance testnet integration
│   ├── trade_logger.py          # Trade history management
│   └── requirements.txt         # Python dependencies
├── config/
│   └── config.json             # Configuration file
├── logs/
│   └── trades.csv              # Trade history
└── docs/
    └── system_diagram.md       # System flow documentation

## Quick Start
1. Set up Binance testnet API keys
2. Install Python dependencies: `pip install -r python_bot/requirements.txt`
3. Configure API keys in `config/config.json`
4. Run webhook server: `python python_bot/webhook_server.py`
5. Deploy Pine Script to TradingView
6. Set up TradingView webhook alerts

## Strategy Overview
- Uses RSI + EMA crossover for signal generation
- RSI oversold/overbought levels: 30/70
- EMA periods: 9 and 21
- Executes market orders on Binance testnet