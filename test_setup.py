#!/usr/bin/env python3
"""
Wellness Check - Setup Test Script
Run this to verify your installation is working correctly
"""

import os
import sys
import importlib
import requests
from pathlib import Path

def print_header(title):
    print(f"\n{'='*60}")
    print(f"🧪 {title}")
    print(f"{'='*60}")

def print_success(message):
    print(f"✅ {message}")

def print_error(message):
    print(f"❌ {message}")

def print_warning(message):
    print(f"⚠️  {message}")

def print_info(message):
    print(f"ℹ️  {message}")

def test_python_version():
    """Test Python version"""
    print_header("Python Version Check")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print_success(f"Python {version.major}.{version.minor}.{version.micro} - Compatible")
        return True
    else:
        print_error(f"Python {version.major}.{version.minor}.{version.micro} - Requires Python 3.8+")
        return False

def test_dependencies():
    """Test if all required packages are installed"""
    print_header("Dependencies Check")
    
    required_packages = [
        'flask',
        'flask_sqlalchemy',
        'flask_login',
        'werkzeug',
        'requests',
        'mysqlclient'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print_success(f"{package} - Installed")
        except ImportError:
            print_error(f"{package} - Missing")
            missing_packages.append(package)
    
    if missing_packages:
        print_warning(f"Missing packages: {', '.join(missing_packages)}")
        print_info("Run: pip install -r backend/requirements.txt")
        return False
    
    return True

def test_folder_structure():
    """Test if folder structure is correct"""
    print_header("Folder Structure Check")
    
    required_folders = [
        'backend',
        'frontend',
        'frontend/templates',
        'frontend/static',
        'frontend/static/css',
        'frontend/static/js',
        'frontend/static/images'
    ]
    
    required_files = [
        'backend/app.py',
        'backend/requirements.txt',
        'frontend/templates/base.html',
        'frontend/templates/index.html',
        'frontend/static/css/custom.css',
        'frontend/static/js/main.js',
        'run.py'
    ]
    
    all_good = True
    
    # Check folders
    for folder in required_folders:
        if os.path.exists(folder):
            print_success(f"📁 {folder} - Exists")
        else:
            print_error(f"📁 {folder} - Missing")
            all_good = False
    
    # Check files
    for file in required_files:
        if os.path.exists(file):
            print_success(f"📄 {file} - Exists")
        else:
            print_error(f"📄 {file} - Missing")
            all_good = False
    
    return all_good

def test_flask_app():
    """Test if Flask app can be imported"""
    print_header("Flask App Test")
    
    try:
        # Add backend to path
        sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))
        
        # Import Flask app
        from backend.app import app
        
        print_success("Flask app imported successfully")
        print_info(f"App name: {app.name}")
        print_info(f"Template folder: {app.template_folder}")
        print_info(f"Static folder: {app.static_folder}")
        
        return True
        
    except Exception as e:
        print_error(f"Failed to import Flask app: {str(e)}")
        return False

def test_database_connection():
    """Test database connection"""
    print_header("Database Connection Test")
    
    try:
        from backend.app import db
        
        # Try to connect to database
        db.engine.connect()
        print_success("Database connection successful")
        return True
        
    except Exception as e:
        print_error(f"Database connection failed: {str(e)}")
        print_warning("Make sure MySQL is running and credentials are correct")
        print_info("Check your .env file in the backend folder")
        return False

def test_environment_file():
    """Test if environment file exists"""
    print_header("Environment Configuration")
    
    env_file = 'backend/.env'
    env_example = 'backend/env.example'
    
    if os.path.exists(env_file):
        print_success(".env file exists")
        
        # Check if it has required variables
        with open(env_file, 'r') as f:
            content = f.read()
            
        required_vars = ['DATABASE_URL', 'SECRET_KEY']
        missing_vars = []
        
        for var in required_vars:
            if var in content:
                print_success(f"{var} - Configured")
            else:
                print_warning(f"{var} - Missing")
                missing_vars.append(var)
        
        if missing_vars:
            print_info("Copy from env.example and configure missing variables")
            return False
        
        return True
        
    else:
        print_error(".env file missing")
        if os.path.exists(env_example):
            print_info("Copy backend/env.example to backend/.env and configure")
        return False

def test_web_access():
    """Test if the web server can start"""
    print_header("Web Server Test")
    
    try:
        import threading
        import time
        from backend.app import app
        
        # Start Flask app in a separate thread
        def run_app():
            app.run(debug=False, host='127.0.0.1', port=5001)
        
        thread = threading.Thread(target=run_app, daemon=True)
        thread.start()
        
        # Wait for server to start
        time.sleep(3)
        
        # Test if server responds
        try:
            response = requests.get('http://127.0.0.1:5001', timeout=5)
            if response.status_code == 200:
                print_success("Web server started successfully")
                print_info("Server accessible at http://127.0.0.1:5001")
                return True
            else:
                print_error(f"Server responded with status {response.status_code}")
                return False
        except requests.exceptions.RequestException:
            print_error("Could not connect to web server")
            return False
            
    except Exception as e:
        print_error(f"Failed to start web server: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("🌟 Wellness Check - Setup Verification")
    print("This script will test your installation and configuration")
    
    tests = [
        ("Python Version", test_python_version),
        ("Dependencies", test_dependencies),
        ("Folder Structure", test_folder_structure),
        ("Flask App", test_flask_app),
        ("Environment Config", test_environment_file),
        ("Database Connection", test_database_connection),
        ("Web Server", test_web_access)
    ]
    
    results = []
    
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print_error(f"Test '{test_name}' failed with exception: {str(e)}")
            results.append((test_name, False))
    
    # Summary
    print_header("Test Summary")
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    print(f"Tests passed: {passed}/{total}")
    
    if passed == total:
        print_success("🎉 All tests passed! Your setup is ready.")
        print_info("Run 'python run.py' to start the application")
    else:
        print_warning("⚠️  Some tests failed. Please fix the issues above.")
        print_info("Check the TESTING_GUIDE.md for detailed instructions")
    
    # Failed tests
    failed_tests = [name for name, result in results if not result]
    if failed_tests:
        print("\nFailed tests:")
        for test in failed_tests:
            print(f"  ❌ {test}")

if __name__ == '__main__':
    main()
