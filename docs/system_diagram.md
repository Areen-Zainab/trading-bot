# Trading Bot System Flow

## Architecture Overview

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐    ┌──────────────────┐
│   TradingView   │    │   Webhook Server │    │ Exchange Client │    │ Binance Testnet  │
│   Pine Script   │───▶│   (Flask/Python) │───▶│    (Python)     │───▶│      API         │
└─────────────────┘    └──────────────────┘    └─────────────────┘    └──────────────────┘
         │                        │                        │                        │
         │                        ▼                        ▼                        ▼
         │              ┌──────────────────┐    ┌─────────────────┐    ┌──────────────────┐
         │              │   Trade Logger   │    │  Error Handler  │    │   Order Response │
         │              │   (CSV/JSON)     │    │   & Validator   │    │   & Confirmation │
         │              └──────────────────┘    └─────────────────┘    └──────────────────┘
         │
         ▼
┌─────────────────┐
│   Alert System │
│   (JSON Payload)│
└─────────────────┘
```

## Data Flow

### 1. Signal Generation (TradingView)
- Pine Script monitors RSI and EMA indicators
- Generates buy/sell signals based on conditions:
  - **Buy**: RSI < 30 (oversold) + Fast EMA > Slow EMA (bullish trend)
  - **Sell**: RSI > 70 (overbought) + Fast EMA < Slow EMA (bearish trend)
- Creates JSON alert payload with signal data

### 2. Webhook Transmission
```json
{
  "signal": "buy",
  "symbol": "BTCUSDT",
  "price": 45000.50,
  "timestamp": "2024-01-01T12:00:00Z",
  "rsi": 25.5
}
```

### 3. Python Server Processing
- Receives POST request at `/webhook` endpoint
- Validates JSON payload structure
- Logs incoming webhook data
- Parses signal type and parameters

### 4. Trade Execution Logic
```python
if signal == 'buy':
    # Check USDT balance
    # Place market buy order
elif signal == 'sell':
    # Check asset balance  
    # Place market sell order
```

### 5. Exchange Integration
- Connects to Binance Testnet API
- Validates account permissions
- Executes market orders
- Returns order confirmation

### 6. Logging & Monitoring
- Logs all webhook receipts
- Records trade execution results
- Stores trade history in CSV format
- Provides status endpoints for monitoring

## Error Handling

### Webhook Level
- Invalid JSON format
- Missing required fields
- Authentication failures

### Exchange Level
- Insufficient balance
- Invalid symbol
- API rate limits
- Network connectivity

### Application Level
- Configuration errors
- File system permissions
- Logging failures

## Security Measures

1. **Testnet Only**: All trading occurs on Binance testnet
2. **API Key Validation**: Verifies testnet API credentials
3. **Input Sanitization**: Validates all webhook inputs
4. **Error Logging**: Comprehensive error tracking
5. **Balance Checks**: Prevents overdraft scenarios

## Monitoring Endpoints

- `GET /` - Health check
- `GET /status` - System status and balances
- `GET /trades` - Recent trade history
- `POST /test` - Test webhook functionality

## Configuration Management

All settings centralized in `config/config.json`:
- API credentials
- Trading parameters
- Logging preferences
- Server configuration