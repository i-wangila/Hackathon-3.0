#!/usr/bin/env python3
"""
Simple test to verify Wellness Check website is working
"""

import requests
import time

def test_website():
    print("🌟 Testing Wellness Check Website...")
    print("=" * 50)
    
    try:
        # Test homepage
        print("Testing homepage...")
        response = requests.get('http://localhost:5000', timeout=10)
        
        if response.status_code == 200:
            print("✅ Homepage loaded successfully!")
            
            # Check for key content
            content = response.text.lower()
            
            if 'wellness check' in content:
                print("✅ Website title found")
            else:
                print("❌ Website title not found")
                
            if 'css/custom.css' in content:
                print("✅ Custom CSS file linked")
            else:
                print("❌ Custom CSS file not linked")
                
            if 'js/main.js' in content:
                print("✅ JavaScript file linked")
            else:
                print("❌ JavaScript file not linked")
                
            if 'bootstrap' in content:
                print("✅ Bootstrap CSS loaded")
            else:
                print("❌ Bootstrap CSS not loaded")
                
            if 'font-awesome' in content:
                print("✅ Font Awesome loaded")
            else:
                print("❌ Font Awesome not loaded")
                
            print("\n🎉 Website is working! Open http://localhost:5000 in your browser")
            
        else:
            print(f"❌ Website returned status code: {response.status_code}")
            
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to website")
        print("💡 Make sure to run: python run.py")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == '__main__':
    test_website()
