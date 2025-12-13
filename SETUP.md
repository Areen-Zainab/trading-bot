# Trading Bot Setup Guide

## Prerequisites

1. **Python 3.8+** installed
2. **TradingView account** (free tier works)
3. **Binance Testnet account** for demo trading

## Step 1: Binance Testnet Setup

1. Visit [Binance Testnet](https://testnet.binance.vision/)
2. Create account or login with GitHub
3. Generate API Key and Secret:
   - Go to API Management
   - Create new API key
   - Enable "Enable Spot & Margin Trading"
   - Copy API Key and Secret Key

## Step 2: Configure API Keys

1. Open `config/config.json`
2. Replace placeholder values:
```json
{
  "binance": {
    "api_key": "YOUR_ACTUAL_TESTNET_API_KEY",
    "api_secret": "YOUR_ACTUAL_TESTNET_SECRET_KEY",
    "testnet": true,
    "base_url": "https://testnet.binance.vision"
  }
}
```

## Step 3: Install Python Dependencies

```bash
cd python_bot
pip install -r requirements.txt
```

## Step 4: Test Exchange Connection

```bash
python python_bot/exchange_client.py
```

Expected output:
```
✅ Successfully connected to Binance Testnet
Account status: SPOT
USDT Balance: 10000.0
BTC Balance: 1.0
BTC Price: $45000.50
```

## Step 5: Start Webhook Server

```bash
python webhook_server.py
```

Server will start on `http://localhost:5000`

## Step 6: TradingView Setup

### Deploy Pine Script
1. Open TradingView
2. Go to Pine Editor
3. Copy content from `pine_script/trading_strategy.txt`
4. Click "Add to Chart"

### Create Webhook Alert
1. Right-click on chart → "Add Alert"
2. Condition: Select your strategy
3. Options: "Once Per Bar Close"
4. Webhook URL: `http://YOUR_SERVER_IP:5000/webhook`
5. Message: Leave default (script handles JSON)

## Step 7: Test the System

### Test Webhook Endpoint
```bash
curl -X POST http://localhost:5000/test
```

### Test Manual Signal
```bash
curl -X POST http://localhost:5000/webhook \
  -H "Content-Type: application/json" \
  -d '{"signal": "buy", "symbol": "BTCUSDT", "price": 45000}'
```

### Check Status
```bash
curl http://localhost:5000/status
```

## Step 8: Monitor Trading

- **Webhook logs**: `logs/webhook.log`
- **Trade history**: `logs/trades.csv`
- **Status endpoint**: `http://localhost:5000/status`
- **Recent trades**: `http://localhost:5000/trades`

## Troubleshooting

### Common Issues

1. **"Exchange client not initialized"**
   - Check API keys in config.json
   - Verify Binance testnet connectivity

2. **"Insufficient balance"**
   - Check testnet account has USDT
   - Reduce quantity in config.json

3. **"Webhook not received"**
   - Verify server is running on correct port
   - Check firewall settings
   - Use ngrok for external access

### Getting Testnet Funds

1. Go to [Binance Testnet Faucet](https://testnet.binance.vision/)
2. Add test USDT and BTC to your account
3. Default amounts: 10,000 USDT, 1 BTC

### External Access (Optional)

For TradingView to reach your local server:

```bash
# Install ngrok
npm install -g ngrok

# Expose local server
ngrok http 5000
```

Use the ngrok URL in TradingView webhook settings.

## File Structure After Setup

```
├── config/
│   └── config.json              # ✅ API keys configured
├── logs/
│   ├── trades.csv              # ✅ Trade history
│   └── webhook.log             # ✅ Webhook logs
├── python_bot/
│   ├── webhook_server.py       # ✅ Running server
│   ├── exchange_client.py      # ✅ Connected to testnet
│   └── trade_logger.py         # ✅ Logging trades
└── pine_script/
    └── trading_strategy.txt    # ✅ Deployed to TradingView
```

## Next Steps

1. Monitor initial trades in testnet
2. Adjust strategy parameters if needed
3. Review trade performance in logs
4. Document results for assignment submission