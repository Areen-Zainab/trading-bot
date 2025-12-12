#!/usr/bin/env python3
"""
Test script for the Trading Bot system
Tests all components and generates sample data for demonstration
"""

import requests
import json
import time
import sys
import os
from datetime import datetime

# Add python_bot to path
sys.path.append('python_bot')

def test_webhook_server():
    """Test if webhook server is running"""
    try:
        response = requests.get('http://localhost:5000/')
        if response.status_code == 200:
            print("✅ Webhook server is running")
            return True
        else:
            print(f"❌ Webhook server returned status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to webhook server. Is it running?")
        print("   Run: python python_bot/webhook_server.py")
        return False

def test_exchange_connection():
    """Test exchange client connection"""
    try:
        from python_bot.exchange_client import BinanceTestnetClient
        client = BinanceTestnetClient()
        account = client.get_account_info()
        if account:
            print("✅ Exchange client connected to Binance Testnet")
            usdt_balance = client.get_balance('USDT')
            print(f"   USDT Balance: {usdt_balance}")
            return True
        else:
            print("❌ Exchange client failed to get account info")
            return False
    except Exception as e:
        print(f"❌ Exchange client error: {e}")
        print("   Check your API keys in config/config.json")
        return False

def send_test_signals():
    """Send test trading signals to webhook"""
    test_signals = [
        {
            "signal": "buy",
            "symbol": "BTCUSDT",
            "price": 45000.50,
            "timestamp": datetime.now().isoformat(),
            "rsi": 25.5
        },
        {
            "signal": "sell", 
            "symbol": "BTCUSDT",
            "price": 46200.75,
            "timestamp": datetime.now().isoformat(),
            "rsi": 75.2
        },
        {
            "signal": "close_long",
            "symbol": "BTCUSDT", 
            "price": 46500.25,
            "timestamp": datetime.now().isoformat(),
            "rsi": 65.8
        }
    ]
    
    print("\n📡 Sending test signals...")
    
    for i, signal in enumerate(test_signals, 1):
        try:
            print(f"\n{i}. Sending {signal['signal'].upper()} signal...")
            response = requests.post(
                'http://localhost:5000/webhook',
                json=signal,
                headers={'Content-Type': 'application/json'}
            )
            
            if response.status_code == 200:
                result = response.json()
                execution = result.get('execution_result', {})
                if execution.get('success'):
                    print(f"   ✅ Signal processed successfully")
                else:
                    print(f"   ⚠️  Signal processed but trade failed: {execution.get('error', 'Unknown error')}")
            else:
                print(f"   ❌ Signal failed with status {response.status_code}")
                
            # Wait between signals
            time.sleep(2)
            
        except Exception as e:
            print(f"   ❌ Error sending signal: {e}")

def check_system_status():
    """Check overall system status"""
    try:
        response = requests.get('http://localhost:5000/status')
        if response.status_code == 200:
            status = response.json()
            print("\n📊 System Status:")
            print(f"   Server: {status['server']['status']}")
            print(f"   Exchange Connected: {status['exchange']['connected']}")
            print(f"   Testnet Mode: {status['exchange'].get('testnet', 'Unknown')}")
            
            if 'balances' in status:
                print(f"   USDT Balance: {status['balances']['USDT']}")
                print(f"   BTC Balance: {status['balances']['BTC']}")
            
            if 'trading' in status:
                trading = status['trading']
                print(f"   Total Trades: {trading.get('total_trades', 0)}")
                print(f"   Success Rate: {trading.get('success_rate', 0)}%")
                
            return True
        else:
            print(f"❌ Status check failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error checking status: {e}")
        return False

def check_trade_history():
    """Check trade history"""
    try:
        response = requests.get('http://localhost:5000/trades?limit=5')
        if response.status_code == 200:
            data = response.json()
            trades = data.get('trades', [])
            print(f"\n📈 Recent Trades ({len(trades)} found):")
            
            if trades:
                for trade in trades[-3:]:  # Show last 3 trades
                    status_icon = "✅" if trade.get('success') else "❌"
                    print(f"   {status_icon} {trade.get('timestamp', 'N/A')[:19]} - "
                          f"{trade.get('signal', 'N/A').upper()} {trade.get('symbol', 'N/A')} "
                          f"@ ${trade.get('price', 0)}")
            else:
                print("   No trades found")
                
            return True
        else:
            print(f"❌ Trade history check failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Error checking trade history: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Trading Bot System Test")
    print("=" * 50)
    
    # Test 1: Webhook Server
    print("\n1. Testing Webhook Server...")
    server_ok = test_webhook_server()
    
    if not server_ok:
        print("\n❌ Cannot proceed without webhook server running")
        return
    
    # Test 2: Exchange Connection
    print("\n2. Testing Exchange Connection...")
    exchange_ok = test_exchange_connection()
    
    # Test 3: System Status
    print("\n3. Checking System Status...")
    status_ok = check_system_status()
    
    # Test 4: Send Test Signals (only if exchange is working)
    if exchange_ok:
        print("\n4. Testing Signal Processing...")
        send_test_signals()
        
        # Wait a moment then check results
        time.sleep(3)
        
        print("\n5. Checking Trade History...")
        check_trade_history()
    else:
        print("\n4. Skipping signal tests (exchange not connected)")
    
    # Final Summary
    print("\n" + "=" * 50)
    print("🏁 Test Summary:")
    print(f"   Webhook Server: {'✅' if server_ok else '❌'}")
    print(f"   Exchange Client: {'✅' if exchange_ok else '❌'}")
    print(f"   System Status: {'✅' if status_ok else '❌'}")
    
    if server_ok and exchange_ok and status_ok:
        print("\n🎉 All systems operational! Ready for TradingView integration.")
        print("\nNext steps:")
        print("1. Deploy Pine Script to TradingView")
        print("2. Set up webhook alert with URL: http://localhost:5000/webhook")
        print("3. Monitor trades at: http://localhost:5000/status")
    else:
        print("\n⚠️  Some components need attention before going live.")

if __name__ == "__main__":
    main()