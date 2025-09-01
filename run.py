#!/usr/bin/env python3
"""
Wellness Check - Main Application Runner
Run this script to start the Flask application
"""

import sys
import os

# Add the backend directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

# Import and run the Flask app
from backend.app import app

if __name__ == '__main__':
    print("🌟 Starting Wellness Check...")
    print("📍 Location: http://localhost:5000")
    print("📱 Mobile-friendly mental health platform")
    print("🇰🇪 Designed for Kenya with Intasend payments")
    print("\n" + "="*50)
    
    # Run the Flask application
    app.run(debug=True, host='0.0.0.0', port=5000)
