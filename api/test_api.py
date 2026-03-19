#!/usr/bin/env python3
"""
API Test Script - Ajan Sistemi
===============================
Local veya production API'yi test etmek için
"""

import requests
import json
import sys

# API Base URL - Değiştirin!
BASE_URL = "http://localhost:5000"  # Local test
# BASE_URL = "https://your-project.vercel.app"  # Production

class Colors:
    GREEN = '\033[92m'
    RED = '\033[91m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    END = '\033[0m'

def print_success(msg):
    print(f"{Colors.GREEN}✓ {msg}{Colors.END}")

def print_error(msg):
    print(f"{Colors.RED}✗ {msg}{Colors.END}")

def print_info(msg):
    print(f"{Colors.BLUE}→ {msg}{Colors.END}")

def print_warning(msg):
    print(f"{Colors.YELLOW}⚠ {msg}{Colors.END}")

def test_health():
    """Test health endpoint"""
    print_info("Testing /api/health")
    try:
        response = requests.get(f"{BASE_URL}/api/health")
        if response.status_code == 200:
            data = response.json()
            print_success(f"Health check passed: {data['status']}")
            print(f"   Agents available: {data['agents_available']}")
            return True
        else:
            print_error(f"Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Connection error: {e}")
        return False

def test_list_agents():
    """Test list agents endpoint"""
    print_info("Testing /api/agents")
    try:
        response = requests.get(f"{BASE_URL}/api/agents")
        if response.status_code == 200:
            data = response.json()
            print_success(f"Listed {data['total']} agents")
            for agent_id, info in data['agents'].items():
                print(f"   {info['icon']} {agent_id}: {info['name']}")
            return True
        else:
            print_error(f"List agents failed: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Error: {e}")
        return False

def test_ajan1():
    """Test Ajan 1 - Web Scraper"""
    print_info("Testing Ajan 1 - Web Scraper")

    # Test 1: Fetch JSON
    payload = {
        "action": "fetch_json",
        "url": "https://jsonplaceholder.typicode.com/posts/1"
    }

    try:
        response = requests.post(
            f"{BASE_URL}/api/agents/ajan1/execute",
            json=payload
        )

        if response.status_code == 200:
            data = response.json()
            print_success("Ajan 1 - fetch_json successful")
            print(f"   Title: {data['data'].get('title', 'N/A')[:50]}...")
            return True
        else:
            print_error(f"Ajan 1 failed: {response.status_code}")
            print(f"   {response.text}")
            return False
    except Exception as e:
        print_error(f"Error: {e}")
        return False

def test_ajan2():
    """Test Ajan 2 - File Processor"""
    print_info("Testing Ajan 2 - File Processor")

    payload = {
        "action": "scan_directory",
        "path": ".",
        "extension": ".py"
    }

    try:
        response = requests.post(
            f"{BASE_URL}/api/agents/ajan2/execute",
            json=payload
        )

        if response.status_code == 200:
            data = response.json()
            print_success(f"Ajan 2 - scan_directory successful")
            print(f"   Found {data['total']} Python files")
            return True
        else:
            print_error(f"Ajan 2 failed: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Error: {e}")
        return False

def test_ajan3():
    """Test Ajan 3 - API Tester"""
    print_info("Testing Ajan 3 - API Tester")

    payload = {
        "action": "test_endpoint",
        "base_url": "https://jsonplaceholder.typicode.com",
        "method": "GET",
        "endpoint": "/posts/1",
        "expected_status": 200
    }

    try:
        response = requests.post(
            f"{BASE_URL}/api/agents/ajan3/execute",
            json=payload
        )

        if response.status_code == 200:
            data = response.json()
            result = data['result']
            print_success(f"Ajan 3 - test_endpoint successful")
            print(f"   Status: {result['status_code']}")
            print(f"   Response time: {result['elapsed_time']}s")
            return True
        else:
            print_error(f"Ajan 3 failed: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Error: {e}")
        return False

def test_ajan4():
    """Test Ajan 4 - Database Manager"""
    print_info("Testing Ajan 4 - Database Manager")

    payload = {
        "action": "execute_query",
        "db_path": "/tmp/test.db",
        "query": "SELECT sqlite_version()"
    }

    try:
        response = requests.post(
            f"{BASE_URL}/api/agents/ajan4/execute",
            json=payload
        )

        if response.status_code == 200:
            data = response.json()
            print_success("Ajan 4 - execute_query successful")
            print(f"   SQLite version: {data['result'][0] if data['result'] else 'N/A'}")
            return True
        else:
            print_error(f"Ajan 4 failed: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Error: {e}")
        return False

def test_ajan5():
    """Test Ajan 5 - Report Generator"""
    print_info("Testing Ajan 5 - Report Generator")

    payload = {
        "action": "create_dashboard",
        "stats": [
            {"label": "Total Tests", "value": "5"},
            {"label": "Success Rate", "value": "100%"}
        ]
    }

    try:
        response = requests.post(
            f"{BASE_URL}/api/agents/ajan5/execute",
            json=payload
        )

        if response.status_code == 200:
            data = response.json()
            print_success("Ajan 5 - create_dashboard successful")
            print(f"   Dashboard file: {data.get('dashboard_file', 'N/A')}")
            return True
        else:
            print_error(f"Ajan 5 failed: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Error: {e}")
        return False

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("AJAN SISTEMI API TEST")
    print("="*60)
    print(f"Base URL: {BASE_URL}\n")

    tests = [
        ("Health Check", test_health),
        ("List Agents", test_list_agents),
        ("Ajan 1 - Web Scraper", test_ajan1),
        ("Ajan 2 - File Processor", test_ajan2),
        ("Ajan 3 - API Tester", test_ajan3),
        ("Ajan 4 - Database Manager", test_ajan4),
        ("Ajan 5 - Report Generator", test_ajan5),
    ]

    results = {}
    for name, test_func in tests:
        print(f"\n{'─'*60}")
        success = test_func()
        results[name] = success

    # Summary
    print(f"\n{'='*60}")
    print("TEST SUMMARY")
    print("="*60)

    passed = sum(1 for r in results.values() if r)
    total = len(results)

    for test_name, success in results.items():
        status = "✓ PASS" if success else "✗ FAIL"
        color = Colors.GREEN if success else Colors.RED
        print(f"{color}{status}{Colors.END} - {test_name}")

    print(f"\n{passed}/{total} tests passed ({(passed/total)*100:.1f}%)")

    if passed == total:
        print_success("All tests passed! 🎉")
        return 0
    else:
        print_warning(f"{total - passed} test(s) failed")
        return 1

if __name__ == "__main__":
    if len(sys.argv) > 1:
        BASE_URL = sys.argv[1]
        print(f"Using custom base URL: {BASE_URL}")

    sys.exit(main())
