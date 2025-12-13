from flask import Flask, request, jsonify, render_template
import json
import logging
from datetime import datetime
import os
import sys

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from exchange_client import BinanceTestnetClient
from trade_logger import TradeLogger

# Initialize Flask app
app = Flask(__name__)

# Load configuration
with open('config/config.json', 'r') as f:
    config = json.load(f)

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/webhook.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Initialize components
try:
    exchange_client = BinanceTestnetClient()
    trade_logger = TradeLogger()
    logger.info("Successfully initialized exchange client and trade logger")
except Exception as e:
    logger.error(f"❌ Failed to initialize components: {e}")
    exchange_client = None
    trade_logger = None

@app.route('/', methods=['GET'])
def health_check():
    """Health check endpoint - redirect to dashboard"""
    return '''
    <html>
    <head>
        <title>Trading Bot Server</title>
        <style>
            body { font-family: Arial, sans-serif; text-align: center; padding: 50px; background: #f5f5f5; }
            .container { max-width: 600px; margin: 0 auto; background: white; padding: 40px; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); }
            .btn { display: inline-block; padding: 15px 30px; background: #667eea; color: white; text-decoration: none; border-radius: 5px; margin: 10px; }
            .btn:hover { background: #5a67d8; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 Trading Bot Server</h1>
            <p>Your automated trading system is running successfully!</p>
            <p><strong>Status:</strong> ✅ Online</p>
            <p><strong>Exchange:</strong> 🔗 Connected to Binance Testnet</p>
            <br>
            <a href="/dashboard" class="btn">📊 Open Dashboard</a>
            <a href="/status" class="btn">📋 View Status JSON</a>
            <a href="/trades" class="btn">📈 View Trades</a>
        </div>
    </body>
    </html>
    '''

@app.route('/webhook', methods=['POST'])
def handle_webhook():
    """Handle incoming webhooks from TradingView"""
    try:
        # Get JSON data from request
        webhook_data = request.get_json()
        
        if not webhook_data:
            logger.warning("Received empty webhook data")
            return jsonify({'error': 'No JSON data received'}), 400
        
        # Log incoming webhook
        if trade_logger:
            trade_logger.log_webhook_received(webhook_data)
        
        logger.info(f"Received webhook: {webhook_data}")
        
        # Validate required fields
        if 'signal' not in webhook_data:
            logger.error("Missing 'signal' field in webhook data")
            return jsonify({'error': 'Missing signal field'}), 400
        
        # Check if exchange client is available
        if not exchange_client:
            logger.error("Exchange client not initialized")
            return jsonify({'error': 'Exchange client not available'}), 500
        
        # Execute the trading signal
        execution_result = exchange_client.execute_signal(webhook_data)
        
        # Log trade execution
        if trade_logger:
            trade_logger.log_trade_execution(webhook_data, execution_result)
        
        # Return response
        response = {
            'status': 'processed',
            'timestamp': datetime.now().isoformat(),
            'webhook_data': webhook_data,
            'execution_result': execution_result
        }
        
        return jsonify(response), 200
        
    except Exception as e:
        logger.error(f"Error processing webhook: {e}")
        return jsonify({
            'error': 'Internal server error',
            'message': str(e),
            'timestamp': datetime.now().isoformat()
        }), 500

@app.route('/status', methods=['GET'])
def get_status():
    """Get server and trading status"""
    try:
        status = {
            'server': {
                'status': 'running',
                'timestamp': datetime.now().isoformat()
            },
            'exchange': {
                'connected': exchange_client is not None,
                'testnet': True
            },
            'logging': {
                'enabled': trade_logger is not None
            }
        }
        
        # Add account info if exchange client is available
        if exchange_client:
            try:
                account_info = exchange_client.get_account_info()
                if account_info:
                    status['exchange']['account_type'] = account_info.get('accountType', 'Unknown')
                    status['exchange']['can_trade'] = account_info.get('canTrade', False)
                    
                    # Add balance info
                    usdt_balance = exchange_client.get_balance('USDT')
                    btc_balance = exchange_client.get_balance('BTC')
                    status['balances'] = {
                        'USDT': usdt_balance,
                        'BTC': btc_balance
                    }
            except Exception as e:
                status['exchange']['error'] = str(e)
        
        # Add trade summary if logger is available
        if trade_logger:
            try:
                trade_summary = trade_logger.get_trade_summary()
                status['trading'] = trade_summary
            except Exception as e:
                status['trading'] = {'error': str(e)}
        
        return jsonify(status), 200
        
    except Exception as e:
        logger.error(f"Error getting status: {e}")
        return jsonify({
            'error': 'Failed to get status',
            'message': str(e)
        }), 500

@app.route('/trades', methods=['GET'])
def get_trades():
    """Get recent trades"""
    try:
        if not trade_logger:
            return jsonify({'error': 'Trade logger not available'}), 500
        
        limit = request.args.get('limit', 10, type=int)
        recent_trades = trade_logger.get_recent_trades(limit)
        
        return jsonify({
            'trades': recent_trades,
            'count': len(recent_trades),
            'timestamp': datetime.now().isoformat()
        }), 200
        
    except Exception as e:
        logger.error(f"Error getting trades: {e}")
        return jsonify({
            'error': 'Failed to get trades',
            'message': str(e)
        }), 500

@app.route('/dashboard')
def dashboard():
    """Main dashboard page"""
    try:
        # Get system status
        status_data = {}
        status_data['server'] = {
            'status': 'running',
            'timestamp': datetime.now().isoformat()
        }
        status_data['exchange'] = {
            'connected': exchange_client is not None,
            'testnet': True
        }
        
        # Add account info if exchange client is available
        if exchange_client:
            try:
                account_info = exchange_client.get_account_info()
                if account_info:
                    status_data['exchange']['account_type'] = account_info.get('accountType', 'Unknown')
                    status_data['exchange']['can_trade'] = account_info.get('canTrade', False)
                    
                    # Add balance info
                    usdt_balance = exchange_client.get_balance('USDT')
                    btc_balance = exchange_client.get_balance('BTC')
                    status_data['balances'] = {
                        'USDT': usdt_balance,
                        'BTC': btc_balance
                    }
                    
                    # Get current BTC price
                    btc_price = exchange_client.get_symbol_price('BTCUSDT')
                    status_data['market'] = {
                        'btc_price': btc_price
                    }
            except Exception as e:
                status_data['exchange']['error'] = str(e)
        
        # Add trade summary if logger is available
        if trade_logger:
            try:
                trade_summary = trade_logger.get_trade_summary()
                status_data['trading'] = trade_summary
                
                # Get recent trades
                recent_trades = trade_logger.get_recent_trades(10)
                status_data['recent_trades'] = recent_trades
            except Exception as e:
                status_data['trading'] = {'error': str(e)}
        
        return render_template('dashboard.html', data=status_data)
        
    except Exception as e:
        logger.error(f"Error in dashboard: {e}")
        return f"Dashboard error: {e}", 500

@app.route('/api/live-data')
def live_data():
    """API endpoint for live dashboard data"""
    try:
        # Get current price and basic stats
        live_data = {
            'timestamp': datetime.now().isoformat(),
            'server_status': 'running'
        }
        
        if exchange_client:
            try:
                btc_price = exchange_client.get_symbol_price('BTCUSDT')
                usdt_balance = exchange_client.get_balance('USDT')
                btc_balance = exchange_client.get_balance('BTC')
                
                live_data.update({
                    'btc_price': btc_price,
                    'usdt_balance': usdt_balance,
                    'btc_balance': btc_balance,
                    'portfolio_value': usdt_balance + (btc_balance * btc_price) if btc_price else usdt_balance
                })
            except Exception as e:
                live_data['exchange_error'] = str(e)
        
        if trade_logger:
            try:
                trade_summary = trade_logger.get_trade_summary()
                live_data['trade_summary'] = trade_summary
            except Exception as e:
                live_data['trade_logger_error'] = str(e)
        
        return jsonify(live_data)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/test', methods=['POST'])
def test_webhook():
    """Test endpoint for webhook functionality"""
    try:
        # Create test signal
        test_signal = {
            'signal': 'buy',
            'symbol': 'BTCUSDT',
            'price': 45000,
            'timestamp': datetime.now().isoformat(),
            'rsi': 25,
            'test': True
        }
        
        logger.info(f"Processing test signal: {test_signal}")
        
        # Log the test webhook
        if trade_logger:
            trade_logger.log_webhook_received(test_signal)
        
        # Execute test signal (if exchange client is available)
        if exchange_client:
            execution_result = exchange_client.execute_signal(test_signal)
            
            # Log test execution
            if trade_logger:
                trade_logger.log_trade_execution(test_signal, execution_result)
            
            return jsonify({
                'status': 'test_completed',
                'test_signal': test_signal,
                'execution_result': execution_result,
                'timestamp': datetime.now().isoformat()
            }), 200
        else:
            return jsonify({
                'status': 'test_completed',
                'test_signal': test_signal,
                'execution_result': {'success': False, 'error': 'Exchange client not available'},
                'timestamp': datetime.now().isoformat()
            }), 200
            
    except Exception as e:
        logger.error(f"Error in test endpoint: {e}")
        return jsonify({
            'error': 'Test failed',
            'message': str(e)
        }), 500

if __name__ == '__main__':
    # Create logs directory
    os.makedirs('logs', exist_ok=True)
    
    # Print startup information
    print("=" * 60)
    print("🚀 TradingView Webhook Server Starting...")
    print("=" * 60)
    print(f"Server: http://{config['webhook']['host']}:{config['webhook']['port']}")
    print(f"Dashboard: http://localhost:{config['webhook']['port']}/dashboard")
    print(f"Webhook URL: http://{config['webhook']['host']}:{config['webhook']['port']}/webhook")
    print(f"Status URL: http://{config['webhook']['host']}:{config['webhook']['port']}/status")
    print(f"Test URL: http://{config['webhook']['host']}:{config['webhook']['port']}/test")
    print("=" * 60)
    
    # Test components on startup
    if exchange_client:
        print("SUCCESS: Exchange client initialized successfully")
        try:
            account = exchange_client.get_account_info()
            if account:
                print(f"SUCCESS: Connected to Binance Testnet - Account Type: {account.get('accountType', 'Unknown')}")
                usdt_balance = exchange_client.get_balance('USDT')
                print(f"BALANCE: USDT Balance: {usdt_balance}")
            else:
                print("WARNING: Connected to Binance Testnet but couldn't fetch account info")
        except Exception as e:
            print(f"WARNING: Exchange client error: {e}")
    else:
        print("ERROR: Exchange client failed to initialize")
    
    if trade_logger:
        print("SUCCESS: Trade logger initialized successfully")
    else:
        print("ERROR: Trade logger failed to initialize")
    
    print("=" * 60)
    print("📊 Ready to receive TradingView webhooks!")
    print("=" * 60)
    
    # Start Flask server
    app.run(
        host=config['webhook']['host'],
        port=config['webhook']['port'],
        debug=False
    )