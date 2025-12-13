import json
import logging
import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from datetime import datetime

class BinanceTestnetClient:
    def __init__(self, config_path='config/config.json'):
        # Handle both running from root and from python_bot directory
        if not os.path.exists(config_path):
            config_path = '../config/config.json'
        """Initialize Binance testnet client with configuration"""
        with open(config_path, 'r') as f:
            self.config = json.load(f)
        
        self.api_key = self.config['binance']['api_key']
        self.api_secret = self.config['binance']['api_secret']
        
        # Initialize Binance client for testnet
        self.client = Client(
            api_key=self.api_key,
            api_secret=self.api_secret,
            testnet=True
        )
        
        # Set up logging
        logging.basicConfig(level=logging.INFO)
        self.logger = logging.getLogger(__name__)
        
    def get_account_info(self):
        """Get account information"""
        try:
            account = self.client.get_account()
            return account
        except BinanceAPIException as e:
            self.logger.error(f"Error getting account info: {e}")
            return None
    
    def get_balance(self, asset='USDT'):
        """Get balance for specific asset"""
        try:
            account = self.get_account_info()
            if account:
                for balance in account['balances']:
                    if balance['asset'] == asset:
                        return float(balance['free'])
            return 0.0
        except Exception as e:
            self.logger.error(f"Error getting balance: {e}")
            return 0.0
    
    def get_symbol_price(self, symbol):
        """Get current price for symbol"""
        try:
            ticker = self.client.get_symbol_ticker(symbol=symbol)
            return float(ticker['price'])
        except BinanceAPIException as e:
            self.logger.error(f"Error getting price for {symbol}: {e}")
            return None
    
    def place_market_order(self, symbol, side, quantity):
        """Place a market order"""
        try:
            # Validate inputs
            if side not in ['BUY', 'SELL']:
                raise ValueError("Side must be 'BUY' or 'SELL'")
            
            # Get current price for logging
            current_price = self.get_symbol_price(symbol)
            
            # Place market order
            order = self.client.order_market(
                symbol=symbol,
                side=side,
                quantity=quantity
            )
            
            self.logger.info(f"Market order placed: {side} {quantity} {symbol} at ~${current_price}")
            return {
                'success': True,
                'order': order,
                'price': current_price,
                'timestamp': datetime.now().isoformat()
            }
            
        except BinanceOrderException as e:
            self.logger.error(f"Order error: {e}")
            return {
                'success': False,
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }
        except BinanceAPIException as e:
            self.logger.error(f"API error: {e}")
            return {
                'success': False,
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }
        except Exception as e:
            self.logger.error(f"Unexpected error: {e}")
            return {
                'success': False,
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }
    
    def execute_signal(self, signal_data):
        """Execute trading signal from TradingView"""
        try:
            signal = signal_data.get('signal', '').lower()
            symbol = signal_data.get('symbol', self.config['trading']['default_symbol'])
            
            # Ensure symbol ends with USDT for testnet
            if not symbol.endswith('USDT'):
                symbol += 'USDT'
            
            quantity = self.config['trading']['default_quantity']
            
            # Execute based on signal type
            if signal == 'buy':
                # Check USDT balance before buying
                usdt_balance = self.get_balance('USDT')
                current_price = self.get_symbol_price(symbol)
                
                if current_price and usdt_balance >= (quantity * current_price):
                    return self.place_market_order(symbol, 'BUY', quantity)
                else:
                    return {
                        'success': False,
                        'error': f'Insufficient USDT balance. Available: {usdt_balance}, Required: {quantity * current_price if current_price else "N/A"}',
                        'timestamp': datetime.now().isoformat()
                    }
                    
            elif signal == 'sell':
                # Check asset balance before selling
                base_asset = symbol.replace('USDT', '')
                asset_balance = self.get_balance(base_asset)
                
                if asset_balance >= quantity:
                    return self.place_market_order(symbol, 'SELL', quantity)
                else:
                    return {
                        'success': False,
                        'error': f'Insufficient {base_asset} balance. Available: {asset_balance}, Required: {quantity}',
                        'timestamp': datetime.now().isoformat()
                    }
                    
            elif signal in ['close_long', 'close_short']:
                # For demo purposes, we'll treat close signals as sell orders
                base_asset = symbol.replace('USDT', '')
                asset_balance = self.get_balance(base_asset)
                
                if asset_balance >= quantity:
                    return self.place_market_order(symbol, 'SELL', quantity)
                else:
                    return {
                        'success': False,
                        'error': f'No position to close. {base_asset} balance: {asset_balance}',
                        'timestamp': datetime.now().isoformat()
                    }
            else:
                return {
                    'success': False,
                    'error': f'Unknown signal: {signal}',
                    'timestamp': datetime.now().isoformat()
                }
                
        except Exception as e:
            self.logger.error(f"Error executing signal: {e}")
            return {
                'success': False,
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }

# Test the client
if __name__ == "__main__":
    client = BinanceTestnetClient()
    
    # Test connection
    account = client.get_account_info()
    if account:
        print("✅ Successfully connected to Binance Testnet")
        print(f"Account status: {account.get('accountType', 'Unknown')}")
        
        # Show balances
        usdt_balance = client.get_balance('USDT')
        btc_balance = client.get_balance('BTC')
        print(f"USDT Balance: {usdt_balance}")
        print(f"BTC Balance: {btc_balance}")
        
        # Test price fetch
        btc_price = client.get_symbol_price('BTCUSDT')
        print(f"BTC Price: ${btc_price}")
    else:
        print("❌ Failed to connect to Binance Testnet")
        print("Please check your API keys in config/config.json")