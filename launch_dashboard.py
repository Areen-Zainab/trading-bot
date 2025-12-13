#!/usr/bin/env python3
"""
Launch script for Trading Bot Dashboard
Starts the server and opens the dashboard in browser
"""

import subprocess
import time
import webbrowser
import requests
import sys
import os

def check_server_running():
    """Check if server is already running"""
    try:
        response = requests.get('http://localhost/status', timeout=2)
        return response.status_code == 200
    except:
        return False

def wait_for_server(max_wait=30):
    """Wait for server to start"""
    print("⏳ Waiting for server to start...")
    for i in range(max_wait):
        if check_server_running():
            print("✅ Server is ready!")
            return True
        time.sleep(1)
        print(f"   Waiting... ({i+1}/{max_wait})")
    return False

def main():
    """Launch the trading bot dashboard"""
    print("🚀 Trading Bot Dashboard Launcher")
    print("=" * 40)
    
    # Check if server is already running
    if check_server_running():
        print("✅ Server is already running!")
    else:
        print("🔄 Starting webhook server...")
        
        # Check if we're in the right directory
        if not os.path.exists('python_bot/webhook_server.py'):
            print("❌ Error: webhook_server.py not found!")
            print("   Make sure you're in the project root directory")
            return
        
        try:
            # Start the server in background
            if sys.platform.startswith('win'):
                # Windows
                subprocess.Popen([
                    'python', 'python_bot/webhook_server.py'
                ], creationflags=subprocess.CREATE_NEW_CONSOLE)
            else:
                # Linux/Mac
                subprocess.Popen([
                    'python3', 'python_bot/webhook_server.py'
                ])
            
            # Wait for server to start
            if not wait_for_server():
                print("❌ Server failed to start within 30 seconds")
                return
                
        except Exception as e:
            print(f"❌ Failed to start server: {e}")
            return
    
    # Open dashboard in browser
    print("\n🌐 Opening dashboard in browser...")
    try:
        webbrowser.open('http://localhost/dashboard')
        print("✅ Dashboard opened!")
        
        print("\n📊 Available URLs:")
        print("   📈 Main Dashboard: http://localhost/dashboard")
        print("   📋 Server Status:  http://localhost/status")
        print("   🔄 Live Data API:  http://localhost/api/live-data")
        print("   📊 Trade History:  http://localhost/trades")
        
        print("\n💡 Tips:")
        print("   • Dashboard auto-refreshes every 30 seconds")
        print("   • Use 'Test Webhook' button to simulate trades")
        print("   • Check console for real-time server logs")
        
    except Exception as e:
        print(f"❌ Failed to open browser: {e}")
        print("   Manually open: http://localhost/dashboard")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"\n❌ Launcher error: {e}")