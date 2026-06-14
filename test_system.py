#!/usr/bin/env python3
"""
Simple test script to verify the phishing detection system
"""

import subprocess
import sys
import os

def run_test(url, expected_status):
    """Run a test case and check the result"""
    try:
        result = subprocess.run([
            sys.executable, 'main.py', '--url', url
        ], capture_output=True, text=True)
        
        output = result.stdout
        print(f"\n{'='*60}")
        print(f"Testing URL: {url}")
        print(f"Expected: {expected_status}")
        print(f"{'='*60}")
        print(output)
        
        # Check if the expected status appears in output
        if expected_status.upper() in output.upper():
            print(f"✅ TEST PASSED: {expected_status} detected correctly")
        else:
            print(f"❌ TEST FAILED: Expected {expected_status}")
        
        return result.returncode
        
    except Exception as e:
        print(f"❌ TEST ERROR: {str(e)}")
        return -1

def main():
    """Run test suite"""
    print("🧪 PHISHING DETECTION SYSTEM - TEST SUITE")
    print("=" * 60)
    
    test_cases = [
        ("https://google.com", "Legitimate URL"),
        ("http://192.168.1.1/login", "Fake Domain"),
        ("https://paypa1-secure.com", "Fake Domain"),
        ("https://bit.ly/test123", "Suspicious URL"),
        ("http://example.com", "Suspicious URL"),
        ("https://very-long-url-with-many-characters-that-exceeds-normal-length-limits.com/path", "Suspicious URL")
    ]
    
    passed = 0
    total = len(test_cases)
    
    for url, expected in test_cases:
        exit_code = run_test(url, expected)
        if expected.upper() in ["LEGITIMATE URL", "SAFE"]:
            expected_code = 0
        elif expected.upper() in ["SUSPICIOUS URL", "SUSPICIOUS"]:
            expected_code = 1
        else:  # DANGEROUS/FAKE DOMAIN
            expected_code = 2
            
        if exit_code == expected_code:
            passed += 1
    
    print(f"\n{'='*60}")
    print(f"📊 TEST RESULTS: {passed}/{total} tests passed")
    print(f"{'='*60}")
    
    if passed == total:
        print("🎉 All tests passed!")
        return 0
    else:
        print("❌ Some tests failed!")
        return 1

if __name__ == "__main__":
    sys.exit(main())