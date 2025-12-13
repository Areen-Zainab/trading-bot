# 🚀 Trading Bot Dashboard

A beautiful, real-time web dashboard for monitoring your automated trading bot system.

## 📊 Features

### **Real-Time Monitoring**
- ✅ **System Status**: Server health, exchange connectivity
- 💰 **Account Balances**: USDT and BTC balances with live prices
- 📈 **Trading Performance**: Success rates, trade counts, total volume
- 📋 **Recent Trades**: Live trade history with detailed information

### **Interactive Features**
- 🔄 **Auto-Refresh**: Updates every 30 seconds automatically
- 🧪 **Test Webhook**: Send test signals directly from dashboard
- 📱 **Mobile Responsive**: Works perfectly on phones and tablets
- 🎨 **Modern UI**: Clean, professional design with smooth animations

### **Quick Actions**
- 📊 View raw JSON status data
- 📋 Access trade history API
- 🔄 Manual refresh functionality
- 🧪 One-click webhook testing

## 🚀 Quick Start

### **Method 1: Auto-Launch (Recommended)**
```bash
python launch_dashboard.py
```
This will:
- Start the webhook server automatically
- Open the dashboard in your browser
- Show you all available URLs

### **Method 2: Manual Launch**
```bash
# Terminal 1: Start the server
python python_bot/webhook_server.py

# Terminal 2: Test the dashboard
python test_dashboard.py
```

### **Method 3: Direct Access**
If server is already running:
- **Dashboard**: http://localhost/dashboard
- **Status API**: http://localhost/status
- **Trades API**: http://localhost/trades

## 📱 Dashboard Sections

### **1. System Status Card**
- Server running status
- Exchange connection status
- Account type (SPOT)
- Testnet mode confirmation

### **2. Account Balances Card**
- Current USDT balance
- Current BTC balance
- Live BTC price from Binance
- Total portfolio value calculation

### **3. Trading Performance Card**
- Total number of trades executed
- Successful vs failed trades
- Success rate percentage
- Total trading volume in USD

### **4. Quick Actions Card**
- Refresh dashboard manually
- View raw JSON data
- Access trade APIs
- Test webhook functionality

### **5. Recent Trades Table**
- Last 10 trades with full details
- Timestamp, signal type, symbol
- Trade side (BUY/SELL), quantity, price
- Success/failure status with color coding

## 🔧 Technical Details

### **Backend Architecture**
- **Flask Web Server**: Serves dashboard and APIs
- **Real-time Data**: Live updates from Binance testnet
- **RESTful APIs**: JSON endpoints for all data
- **Template Engine**: Jinja2 for dynamic HTML

### **Frontend Features**
- **Responsive Design**: CSS Grid and Flexbox
- **Auto-refresh**: JavaScript timer for live updates
- **AJAX Calls**: Asynchronous API requests
- **Modern Styling**: Gradient backgrounds, card layouts

### **API Endpoints**
```
GET  /                    # Landing page with quick links
GET  /dashboard           # Main dashboard interface
GET  /status              # System status JSON
GET  /trades              # Trade history JSON
GET  /api/live-data       # Real-time data API
POST /webhook             # TradingView webhook receiver
POST /test                # Test webhook functionality
```

## 🎨 Dashboard Screenshots

### **Desktop View**
- Clean 4-card layout with metrics
- Full-width trades table
- Professional color scheme
- Hover animations and transitions

### **Mobile View**
- Single-column responsive layout
- Touch-friendly buttons
- Optimized for small screens
- Same functionality as desktop

## 📊 Monitoring Your Trading Bot

### **Real-Time Metrics**
- **System Health**: Green = Online, Red = Offline
- **Balance Changes**: Track USDT/BTC fluctuations
- **Trade Success**: Monitor win/loss ratios
- **Performance**: Track total volume and profits

### **Alert Indicators**
- 🟢 **Green**: System healthy, trades successful
- 🟡 **Yellow**: Warnings, partial functionality
- 🔴 **Red**: Errors, failed connections or trades

### **Data Refresh**
- **Automatic**: Every 30 seconds
- **Manual**: Click refresh button anytime
- **Real-time**: Live price updates from Binance

## 🔧 Troubleshooting

### **Dashboard Won't Load**
```bash
# Check if server is running
python test_dashboard.py

# Restart server if needed
python python_bot/webhook_server.py
```

### **No Trade Data**
- Ensure TradingView alerts are configured
- Check webhook URL is correct
- Verify Pine Script is generating signals

### **Balance Shows Zero**
- Check Binance testnet API keys
- Verify testnet account has funds
- Check API permissions (TRADE enabled)

### **Connection Errors**
- Ensure running as administrator (port 80)
- Check Windows firewall settings
- Verify network connectivity

## 🚀 Advanced Usage

### **Custom Refresh Rate**
Edit the JavaScript in `dashboard.html`:
```javascript
// Change 30000 to desired milliseconds
setTimeout(function() {
    window.location.reload();
}, 30000);
```

### **Additional Metrics**
Add custom metrics by modifying the dashboard route in `webhook_server.py`

### **Styling Customization**
Edit the CSS in `dashboard.html` to match your preferences

## 📈 Integration with Assignment

### **For Your Trading Bot Assignment**
1. **Screenshots**: Capture dashboard showing live trades
2. **Performance Data**: Use metrics for your report
3. **System Demonstration**: Show real-time functionality
4. **Professional Presentation**: Clean, modern interface

### **Documentation Evidence**
- Real-time system monitoring ✅
- Live trade execution ✅
- Performance analytics ✅
- Professional interface ✅
- Complete system integration ✅

## 🎯 Next Steps

1. **Start the dashboard**: `python launch_dashboard.py`
2. **Configure TradingView**: Set webhook to your server
3. **Monitor trades**: Watch live execution in dashboard
4. **Take screenshots**: For assignment documentation
5. **Analyze performance**: Use dashboard metrics

Your trading bot now has a professional, real-time monitoring interface! 🎉