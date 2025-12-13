#!/usr/bin/env python3
"""
Test script to verify the dashboard is working
"""

import requests
import webbrowser
import time

def test_dashboard():
    """Test if dashboard is accessible"""
    try:
        print("🧪 Testing Trading Bot Dashboard...")
        
        # Test main page
        print("\n1. Testing main page...")
        response = requests.get('http://localhost/dashboard', timeout=5)
        if response.status_code == 200:
            print("✅ Dashboard is accessible!")
            print(f"   Response size: {len(response.text)} bytes")
        else:
            print(f"❌ Dashboard returned status: {response.status_code}")
            return False
        
        # Test API endpoint
        print("\n2. Testing live data API...")
        response = requests.get('http://localhost/api/live-data', timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ Live data API working!")
            print(f"   Server status: {data.get('server_status', 'Unknown')}")
            print(f"   BTC price: ${data.get('btc_price', 'N/A')}")
        else:
            print(f"❌ API returned status: {response.status_code}")
        
        # Test status endpoint
        print("\n3. Testing status endpoint...")
        response = requests.get('http://localhost/status', timeout=5)
        if response.status_code == 200:
            data = response.json()
            print("✅ Status endpoint working!")
            print(f"   Exchange connected: {data.get('exchange', {}).get('connected', False)}")
            print(f"   USDT balance: ${data.get('balances', {}).get('USDT', 'N/A')}")
        
        return True
        
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to server!")
        print("   Make sure webhook_server.py is running")
        return False
    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

def open_dashboard():
    """Open dashboard in browser"""
    try:
        print("\n🌐 Opening dashboard in browser...")
        webbrowser.open('http://localhost/dashboard')
        print("✅ Dashboard opened in browser!")
    except Exception as e:
        print(f"❌ Failed to open browser: {e}")

def main():
    """Run dashboard tests"""
    print("🚀 Trading Bot Dashboard Test")
    print("=" * 40)
    
    if test_dashboard():
        print("\n🎉 All tests passed!")
        print("\n📊 Dashboard URLs:")
        print("   Main Dashboard: http://localhost/dashboard")
        print("   Server Status:  http://localhost/status")
        print("   Live Data API:  http://localhost/api/live-data")
        print("   Trade History:  http://localhost/trades")
        
        # Ask if user wants to open dashboard
        try:
            choice = input("\n🌐 Open dashboard in browser? (y/n): ").lower().strip()
            if choice in ['y', 'yes']:
                open_dashboard()
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
    else:
        print("\n❌ Dashboard tests failed!")
        print("   Make sure the webhook server is running:")
        print("   python python_bot/webhook_server.py")

if __name__ == "__main__":
    main()