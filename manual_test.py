#!/usr/bin/env python3
"""
Manual test script to verify webhook server and trading functionality
"""

import requests
import json
from datetime import datetime
import time

def test_server_health():
    """Test if server is responding"""
    try:
        response = requests.get('http://localhost/status', timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ Server Health Check:")
            print(f"   Server Status: {data['server']['status']}")
            print(f"   Exchange Connected: {data['exchange']['connected']}")
            print(f"   USDT Balance: {data.get('balances', {}).get('USDT', 'N/A')}")
            return True
        else:
            print(f"❌ Server returned status: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Server health check failed: {e}")
        return False

def send_test_signals():
    """Send test trading signals"""
    test_signals = [
        {
            "signal": "buy",
            "symbol": "BTCUSDT",
            "price": 90000.50,
            "timestamp": datetime.now().isoformat(),
            "rsi": 25.5
        },
        {
            "signal": "sell",
            "symbol": "BTCUSDT", 
            "price": 91000.75,
            "timestamp": datetime.now().isoformat(),
            "rsi": 75.2
        }
    ]
    
    for i, signal in enumerate(test_signals, 1):
        print(f"\n🔄 Test {i}: Sending {signal['signal'].upper()} signal...")
        
        try:
            response = requests.post(
                'http://localhost/webhook',
                json=signal,
                headers={'Content-Type': 'application/json'},
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                execution = result.get('execution_result', {})
                
                if execution.get('success'):
                    print(f"   ✅ SUCCESS: Trade executed")
                    if 'order' in execution:
                        order = execution['order']
                        print(f"   📊 Order ID: {order.get('orderId', 'N/A')}")
                        print(f"   💰 Quantity: {order.get('executedQty', 'N/A')}")
                        print(f"   💵 Price: ${execution.get('price', 'N/A')}")
                else:
                    print(f"   ⚠️  Signal processed but trade failed:")
                    print(f"   📝 Error: {execution.get('error', 'Unknown error')}")
            else:
                print(f"   ❌ HTTP Error: {response.status_code}")
                print(f"   📝 Response: {response.text}")
                
        except Exception as e:
            print(f"   ❌ Request failed: {e}")
        
        # Wait between signals
        time.sleep(3)

def check_trade_history():
    """Check recent trades"""
    try:
        response = requests.get('http://localhost/trades?limit=5', timeout=5)
        if response.status_code == 200:
            data = response.json()
            trades = data.get('trades', [])
            
            print(f"\n📈 Trade History ({len(trades)} recent trades):")
            if trades:
                for trade in trades:
                    status = "✅ SUCCESS" if trade.get('success') else "❌ FAILED"
                    timestamp = trade.get('timestamp', 'N/A')[:19]
                    signal = trade.get('signal', 'N/A').upper()
                    symbol = trade.get('symbol', 'N/A')
                    price = trade.get('price', 0)
                    
                    print(f"   {status} | {timestamp} | {signal} {symbol} @ ${price}")
                    
                    if not trade.get('success'):
                        print(f"      Error: {trade.get('error_message', 'Unknown')}")
            else:
                print("   No trades found")
        else:
            print(f"❌ Failed to get trade history: {response.status_code}")
    except Exception as e:
        print(f"❌ Trade history check failed: {e}")

def main():
    """Run complete test suite"""
    print("🧪 Trading Bot Manual Test Suite")
    print("=" * 50)
    
    # Test 1: Server Health
    print("\n1️⃣ Testing Server Health...")
    if not test_server_health():
        print("\n❌ Server not responding. Make sure webhook_server.py is running!")
        return
    
    # Test 2: Send Test Signals
    print("\n2️⃣ Testing Signal Processing...")
    send_test_signals()
    
    # Test 3: Check Results
    print("\n3️⃣ Checking Trade Results...")
    time.sleep(2)  # Wait for trades to process
    check_trade_history()
    
    # Final Summary
    print("\n" + "=" * 50)
    print("🏁 Manual Test Complete!")
    print("\nNext Steps:")
    print("1. If tests passed ✅ - Set up TradingView webhook")
    print("2. If tests failed ❌ - Check server logs and API keys")
    print("3. Monitor live signals from TradingView")

if __name__ == "__main__":
    main()