#!/usr/bin/env python3
"""
Wellness Check - Website Test Script
Comprehensive test to verify the website is working correctly
"""

import requests
import time
import sys
import os

def print_header(title):
    print(f"\n{'='*60}")
    print(f"🧪 {title}")
    print(f"{'='*60}")

def print_success(message):
    print(f"✅ {message}")

def print_error(message):
    print(f"❌ {message}")

def print_info(message):
    print(f"ℹ️  {message}")

def test_website_running():
    """Test if the website is running"""
    print_header("Website Connection Test")
    
    try:
        # Test homepage
        response = requests.get('http://localhost:5000', timeout=10)
        if response.status_code == 200:
            print_success("Website is running and accessible")
            print_info(f"Status Code: {response.status_code}")
            print_info("Homepage loaded successfully")
            return True
        else:
            print_error(f"Website responded with status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print_error("Could not connect to website")
        print_info("Make sure the Flask app is running with: python run.py")
        return False
    except Exception as e:
        print_error(f"Error testing website: {str(e)}")
        return False

def test_pages():
    """Test different pages of the website"""
    print_header("Page Testing")
    
    pages = [
        ('/', 'Homepage'),
        ('/about', 'About Page'),
        ('/services', 'Services Page'),
        ('/providers', 'Providers Page'),
        ('/pricing', 'Pricing Page'),
        ('/contact', 'Contact Page'),
        ('/login', 'Login Page'),
        ('/register', 'Register Page')
    ]
    
    base_url = 'http://localhost:5000'
    results = []
    
    for path, name in pages:
        try:
            response = requests.get(f"{base_url}{path}", timeout=5)
            if response.status_code == 200:
                print_success(f"{name} - OK")
                results.append(True)
            else:
                print_error(f"{name} - Status {response.status_code}")
                results.append(False)
        except Exception as e:
            print_error(f"{name} - Error: {str(e)}")
            results.append(False)
    
    return all(results)

def test_responsive_design():
    """Test if the website is responsive"""
    print_header("Responsive Design Test")
    
    try:
        response = requests.get('http://localhost:5000', timeout=5)
        content = response.text
        
        # Check for responsive design indicators
        responsive_indicators = [
            'viewport',
            'bootstrap',
            'responsive',
            'mobile',
            'media query'
        ]
        
        found_indicators = []
        for indicator in responsive_indicators:
            if indicator.lower() in content.lower():
                found_indicators.append(indicator)
        
        if len(found_indicators) >= 2:
            print_success("Responsive design indicators found")
            print_info(f"Found: {', '.join(found_indicators)}")
            return True
        else:
            print_error("Limited responsive design indicators found")
            return False
            
    except Exception as e:
        print_error(f"Error testing responsive design: {str(e)}")
        return False

def test_kenyan_content():
    """Test if Kenyan content is present"""
    print_header("Kenyan Content Test")
    
    try:
        response = requests.get('http://localhost:5000', timeout=5)
        content = response.text
        
        kenyan_indicators = [
            'kenya',
            'nairobi',
            'kenyan',
            'wellness check',
            'charles mbabu',
            'mary kamatu',
            'monica nyatich',
            'intasend',
            'm-pesa'
        ]
        
        found_indicators = []
        for indicator in kenyan_indicators:
            if indicator.lower() in content.lower():
                found_indicators.append(indicator)
        
        if len(found_indicators) >= 5:
            print_success("Kenyan content found")
            print_info(f"Found: {', '.join(found_indicators)}")
            return True
        else:
            print_error("Limited Kenyan content found")
            print_info(f"Found only: {', '.join(found_indicators)}")
            return False
            
    except Exception as e:
        print_error(f"Error testing Kenyan content: {str(e)}")
        return False

def test_styling():
    """Test if custom styling is applied"""
    print_header("Styling Test")
    
    try:
        response = requests.get('http://localhost:5000', timeout=5)
        content = response.text
        
        styling_indicators = [
            'custom.css',
            'bootstrap',
            'font-awesome',
            'inter',
            'gradient',
            'shadow'
        ]
        
        found_indicators = []
        for indicator in styling_indicators:
            if indicator.lower() in content.lower():
                found_indicators.append(indicator)
        
        if len(found_indicators) >= 3:
            print_success("Custom styling found")
            print_info(f"Found: {', '.join(found_indicators)}")
            return True
        else:
            print_error("Limited styling indicators found")
            return False
            
    except Exception as e:
        print_error(f"Error testing styling: {str(e)}")
        return False

def test_frontend_components():
    """Test if frontend components are working"""
    print_header("Frontend Components Test")
    
    try:
        response = requests.get('http://localhost:5000', timeout=5)
        content = response.text
        
        # Check for JavaScript files
        js_indicators = [
            'main.js',
            'chart.js',
            'bootstrap.bundle.min.js'
        ]
        
        js_found = []
        for indicator in js_indicators:
            if indicator.lower() in content.lower():
                js_found.append(indicator)
        
        # Check for CSS files
        css_indicators = [
            'custom.css',
            'bootstrap.min.css',
            'font-awesome'
        ]
        
        css_found = []
        for indicator in css_indicators:
            if indicator.lower() in content.lower():
                css_found.append(indicator)
        
        if len(js_found) >= 2 and len(css_found) >= 2:
            print_success("Frontend components found")
            print_info(f"JS: {', '.join(js_found)}")
            print_info(f"CSS: {', '.join(css_found)}")
            return True
        else:
            print_error("Missing frontend components")
            print_info(f"JS found: {', '.join(js_found)}")
            print_info(f"CSS found: {', '.join(css_found)}")
            return False
            
    except Exception as e:
        print_error(f"Error testing frontend components: {str(e)}")
        return False

def test_accessibility():
    """Test if accessibility features are present"""
    print_header("Accessibility Test")
    
    try:
        response = requests.get('http://localhost:5000', timeout=5)
        content = response.text
        
        accessibility_indicators = [
            'aria-label',
            'aria-controls',
            'aria-expanded',
            'role=',
            'alt=',
            'title='
        ]
        
        found_indicators = []
        for indicator in accessibility_indicators:
            if indicator.lower() in content.lower():
                found_indicators.append(indicator)
        
        if len(found_indicators) >= 3:
            print_success("Accessibility features found")
            print_info(f"Found: {', '.join(found_indicators)}")
            return True
        else:
            print_error("Limited accessibility features found")
            print_info(f"Found only: {', '.join(found_indicators)}")
            return False
            
    except Exception as e:
        print_error(f"Error testing accessibility: {str(e)}")
        return False

def main():
    """Run all tests"""
    print("🌟 Wellness Check - Comprehensive Website Testing")
    print("This script will test if your website is working correctly")
    
    # Check if website is running
    if not test_website_running():
        print("\n❌ Website is not running. Please start it first:")
        print("   python run.py")
        return
    
    # Run tests
    tests = [
        ("Pages", test_pages),
        ("Responsive Design", test_responsive_design),
        ("Kenyan Content", test_kenyan_content),
        ("Styling", test_styling),
        ("Frontend Components", test_frontend_components),
        ("Accessibility", test_accessibility)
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
        print_success("🎉 All tests passed! Your website is working perfectly.")
        print_info("You can now access your website at: http://localhost:5000")
    else:
        print_error("⚠️  Some tests failed. Please check the issues above.")
    
    # Failed tests
    failed_tests = [name for name, result in results if not result]
    if failed_tests:
        print("\nFailed tests:")
        for test in failed_tests:
            print(f"  ❌ {test}")
    
    print("\n" + "="*60)
    print("🌟 Wellness Check - Ready to help Kenyans with mental health! 🇰🇪")

if __name__ == '__main__':
    main()
