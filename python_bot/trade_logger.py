import csv
import json
import os
from datetime import datetime
import pandas as pd

class TradeLogger:
    def __init__(self, config_path='config/config.json'):
        """Initialize trade logger with configuration"""
        with open(config_path, 'r') as f:
            self.config = json.load(f)
        
        self.trade_file = self.config['logging']['trade_history_file']
        self.webhook_log = self.config['logging']['webhook_log_file']
        
        # Create logs directory if it doesn't exist
        os.makedirs('logs', exist_ok=True)
        
        # Initialize CSV file with headers if it doesn't exist
        self._initialize_trade_file()
    
    def _initialize_trade_file(self):
        """Initialize trade history CSV file with headers"""
        if not os.path.exists(self.trade_file):
            headers = [
                'timestamp', 'signal', 'symbol', 'side', 'quantity', 
                'price', 'total_value', 'success', 'order_id', 'error_message'
            ]
            with open(self.trade_file, 'w', newline='') as f:
                writer = csv.writer(f)
                writer.writerow(headers)
    
    def log_webhook_received(self, webhook_data):
        """Log incoming webhook data"""
        timestamp = datetime.now().isoformat()
        log_entry = {
            'timestamp': timestamp,
            'type': 'webhook_received',
            'data': webhook_data
        }
        
        # Append to webhook log file
        with open(self.webhook_log, 'a') as f:
            f.write(json.dumps(log_entry) + '\n')
        
        print(f"[{timestamp}] Webhook received: {webhook_data}")
    
    def log_trade_execution(self, signal_data, execution_result):
        """Log trade execution result"""
        timestamp = datetime.now().isoformat()
        
        # Extract data from signal
        signal = signal_data.get('signal', 'unknown')
        symbol = signal_data.get('symbol', 'unknown')
        signal_price = signal_data.get('price', 0)
        
        # Extract data from execution result
        success = execution_result.get('success', False)
        error_message = execution_result.get('error', '')
        
        # Default values
        side = ''
        quantity = 0
        actual_price = 0
        total_value = 0
        order_id = ''
        
        if success and 'order' in execution_result:
            order = execution_result['order']
            side = order.get('side', '')
            quantity = float(order.get('executedQty', 0))
            actual_price = execution_result.get('price', signal_price)
            total_value = quantity * actual_price
            order_id = order.get('orderId', '')
        
        # Prepare CSV row
        row = [
            timestamp, signal, symbol, side, quantity,
            actual_price, total_value, success, order_id, error_message
        ]
        
        # Append to CSV file
        with open(self.trade_file, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(row)
        
        # Log to console
        if success:
            print(f"[{timestamp}] ✅ Trade executed: {side} {quantity} {symbol} at ${actual_price}")
        else:
            print(f"[{timestamp}] ❌ Trade failed: {error_message}")
        
        # Log to webhook file as well
        log_entry = {
            'timestamp': timestamp,
            'type': 'trade_execution',
            'signal_data': signal_data,
            'execution_result': execution_result
        }
        
        with open(self.webhook_log, 'a') as f:
            f.write(json.dumps(log_entry) + '\n')
    
    def get_trade_summary(self):
        """Get summary of all trades"""
        try:
            if not os.path.exists(self.trade_file):
                return {
                    'total_trades': 0,
                    'successful_trades': 0,
                    'failed_trades': 0,
                    'success_rate': 0,
                    'total_volume': 0
                }
            
            df = pd.read_csv(self.trade_file)
            
            if df.empty:
                return {
                    'total_trades': 0,
                    'successful_trades': 0,
                    'failed_trades': 0,
                    'success_rate': 0,
                    'total_volume': 0
                }
            
            total_trades = len(df)
            successful_trades = len(df[df['success'] == True])
            failed_trades = total_trades - successful_trades
            success_rate = (successful_trades / total_trades * 100) if total_trades > 0 else 0
            total_volume = df[df['success'] == True]['total_value'].sum()
            
            return {
                'total_trades': total_trades,
                'successful_trades': successful_trades,
                'failed_trades': failed_trades,
                'success_rate': round(success_rate, 2),
                'total_volume': round(total_volume, 2)
            }
            
        except Exception as e:
            print(f"Error generating trade summary: {e}")
            return {
                'total_trades': 0,
                'successful_trades': 0,
                'failed_trades': 0,
                'success_rate': 0,
                'total_volume': 0,
                'error': str(e)
            }
    
    def get_recent_trades(self, limit=10):
        """Get recent trades"""
        try:
            if not os.path.exists(self.trade_file):
                return []
            
            df = pd.read_csv(self.trade_file)
            
            if df.empty:
                return []
            
            # Get most recent trades
            recent_trades = df.tail(limit).to_dict('records')
            return recent_trades
            
        except Exception as e:
            print(f"Error getting recent trades: {e}")
            return []

# Test the logger
if __name__ == "__main__":
    logger = TradeLogger()
    
    # Test webhook logging
    test_webhook = {
        "signal": "buy",
        "symbol": "BTCUSDT",
        "price": 45000,
        "timestamp": "2024-01-01T12:00:00Z"
    }
    logger.log_webhook_received(test_webhook)
    
    # Test trade logging
    test_execution = {
        "success": True,
        "order": {
            "orderId": "12345",
            "side": "BUY",
            "executedQty": "0.001"
        },
        "price": 45000
    }
    logger.log_trade_execution(test_webhook, test_execution)
    
    # Test summary
    summary = logger.get_trade_summary()
    print(f"Trade Summary: {summary}")
    
    # Test recent trades
    recent = logger.get_recent_trades(5)
    print(f"Recent Trades: {len(recent)} trades found")