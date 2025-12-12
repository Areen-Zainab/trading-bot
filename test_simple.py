#!/usr/bin/env python3
"""
Simple test script for the Trading Bot system (Windows compatible)
"""

import requests
import json
import time
from datetime import datetime

def test_webhook_server():
    """Test if webhook server is running"""
    try:
        response = requests.get('http://localhost:5000/')
        if response.status_code == 200:
            print("SUCCESS: Webhook server is running")
            return True
        else:
            print(f"ERROR: Webhook server returned status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("ERROR: Cannot connect to webhook server")
        print("Make sure to run: python python_bot/webhook_server.py")
        return False

def test_system_status():
    """Check system status"""
    try:
        response = requests.get('http://localhost:5000/status')
        if response.status_code == 200:
            status = response.json()
            print("System Status:")
            print(f"  Server: {status['server']['status']}")
            print(f"  Exchange Connected: {status['exchange']['connected']}")
            print(f"  Testnet Mode: {status['exchange'].get('testnet', 'Unknown')}")
            
            if 'balances' in status:
                print(f"  USDT Balance: {status['balances']['USDT']}")
                print(f"  BTC Balance: {status['balances']['BTC']}")
            
            return True
        else:
            print(f"ERROR: Status check failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"ERROR: Status check failed: {e}")
        return False

def send_test_signal():
    """Send a test trading signal"""
    test_signal = {
        "signal": "buy",
        "symbol": "BTCUSDT",
        "price": 92000.50,
        "timestamp": datetime.now().isoformat(),
        "rsi": 25.5
    }
    
    try:
        print(f"Sending test BUY signal...")
        response = requests.post(
            'http://localhost:5000/webhook',
            json=test_signal,
            headers={'Content-Type': 'application/json'}
        )
        
        if response.status_code == 200:
            result = response.json()
            execution = result.get('execution_result', {})
            if execution.get('success'):
                print("SUCCESS: Test signal processed and trade executed")
            else:
                print(f"WARNING: Signal processed but trade failed: {execution.get('error', 'Unknown error')}")
        else:
            print(f"ERROR: Signal failed with status {response.status_code}")
            
    except Exception as e:
        print(f"ERROR: Failed to send test signal: {e}")

def main():
    """Run all tests"""
    print("Trading Bot System Test")
    print("=" * 50)
    
    # Test 1: Webhook Server
    print("\n1. Testing Webhook Server...")
    server_ok = test_webhook_server()
    
    if not server_ok:
        print("\nCannot proceed without webhook server running")
        return
    
    # Test 2: System Status
    print("\n2. Checking System Status...")
    status_ok = test_system_status()
    
    # Test 3: Send Test Signal
    if status_ok:
        print("\n3. Testing Signal Processing...")
        send_test_signal()
        
        # Wait and check results
        time.sleep(2)
        
        print("\n4. Checking Recent Trades...")
        try:
            response = requests.get('http://localhost:5000/trades?limit=3')
            if response.status_code == 200:
                data = response.json()
                trades = data.get('trades', [])
                print(f"Recent Trades ({len(trades)} found):")
                
                for trade in trades[-2:]:  # Show last 2 trades
                    status_icon = "SUCCESS" if trade.get('success') else "FAILED"
                    print(f"  {status_icon}: {trade.get('timestamp', 'N/A')[:19]} - "
                          f"{trade.get('signal', 'N/A').upper()} {trade.get('symbol', 'N/A')} "
                          f"@ ${trade.get('price', 0)}")
            else:
                print("ERROR: Could not fetch trade history")
        except Exception as e:
            print(f"ERROR: Trade history check failed: {e}")
    
    # Final Summary
    print("\n" + "=" * 50)
    print("Test Summary:")
    print(f"  Webhook Server: {'SUCCESS' if server_ok else 'FAILED'}")
    print(f"  System Status: {'SUCCESS' if status_ok else 'FAILED'}")
    
    if server_ok and status_ok:
        print("\nAll systems operational! Ready for TradingView integration.")
        print("\nNext steps:")
        print("1. Deploy Pine Script to TradingView")
        print("2. Set up webhook alert with URL: http://localhost:5000/webhook")
        print("3. Monitor trades at: http://localhost:5000/status")
    else:
        print("\nSome components need attention before going live.")

if __name__ == "__main__":
    main()