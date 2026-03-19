#!/usr/bin/env python3
"""
AJAN 3 - API Integration & Testing Agent
=========================================
Bu ajan API entegrasyonu, test ve monitoring işlemlerini gerçekleştirir.

Özellikler:
- REST API testi
- API endpoint monitoring
- Load testing
- Response validation
- Authentication handling (Bearer, API Key, OAuth)
"""

import requests
import json
import time
from datetime import datetime
import logging
from urllib.parse import urljoin
import statistics
from concurrent.futures import ThreadPoolExecutor, as_completed

# Logging konfigürasyonu
logging.basicConfig(
    level=logging.INFO,
    format='[AJAN-3] %(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(f'ajan3_log_{datetime.now().strftime("%Y%m%d")}.txt'),
        logging.StreamHandler()
    ]
)

class APITesterAgent:
    """API Integration & Testing Ajanı"""

    def __init__(self, base_url="", timeout=10):
        self.base_url = base_url
        self.timeout = timeout
        self.session = requests.Session()
        self.test_results = []
        logging.info("Ajan-3 başlatıldı: API Tester Agent")

    def set_auth_bearer(self, token):
        """Bearer token authentication"""
        self.session.headers.update({
            'Authorization': f'Bearer {token}'
        })
        logging.info("Bearer token authentication configured")

    def set_auth_api_key(self, key, header_name='X-API-Key'):
        """API Key authentication"""
        self.session.headers.update({
            header_name: key
        })
        logging.info(f"API Key authentication configured: {header_name}")

    def set_base_url(self, url):
        """Base URL'i ayarla"""
        self.base_url = url
        logging.info(f"Base URL set to: {url}")

    def make_request(self, method, endpoint, **kwargs):
        """HTTP request yap"""
        url = urljoin(self.base_url, endpoint)

        try:
            start_time = time.time()
            response = self.session.request(
                method=method.upper(),
                url=url,
                timeout=self.timeout,
                **kwargs
            )
            elapsed_time = time.time() - start_time

            result = {
                'method': method.upper(),
                'url': url,
                'status_code': response.status_code,
                'elapsed_time': round(elapsed_time, 3),
                'response_size': len(response.content),
                'timestamp': datetime.now().isoformat()
            }

            logging.info(f"{method.upper()} {url} - Status: {response.status_code} - Time: {elapsed_time:.3f}s")
            return response, result
        except requests.RequestException as e:
            logging.error(f"Request failed: {e}")
            return None, {'error': str(e)}

    def test_endpoint(self, method, endpoint, expected_status=200, **kwargs):
        """Endpoint testi"""
        response, result = self.make_request(method, endpoint, **kwargs)

        if response:
            result['success'] = response.status_code == expected_status
            result['expected_status'] = expected_status

            try:
                result['response_json'] = response.json()
            except:
                result['response_text'] = response.text[:500]

            self.test_results.append(result)

            if result['success']:
                logging.info(f"✓ Test passed: {method.upper()} {endpoint}")
            else:
                logging.warning(f"✗ Test failed: Expected {expected_status}, got {response.status_code}")

            return result
        else:
            logging.error(f"✗ Test failed: Request error")
            return result

    def load_test(self, method, endpoint, num_requests=100, concurrent=10, **kwargs):
        """Load testing"""
        logging.info(f"Starting load test: {num_requests} requests with {concurrent} concurrent workers")

        start_time = time.time()
        results = []
        errors = 0

        def single_request(_):
            response, result = self.make_request(method, endpoint, **kwargs)
            return result

        with ThreadPoolExecutor(max_workers=concurrent) as executor:
            futures = [executor.submit(single_request, i) for i in range(num_requests)]

            for future in as_completed(futures):
                result = future.result()
                results.append(result)
                if 'error' in result:
                    errors += 1

        total_time = time.time() - start_time

        # İstatistikler
        response_times = [r.get('elapsed_time', 0) for r in results if 'elapsed_time' in r]

        stats = {
            'total_requests': num_requests,
            'successful_requests': num_requests - errors,
            'failed_requests': errors,
            'total_time': round(total_time, 2),
            'requests_per_second': round(num_requests / total_time, 2),
            'avg_response_time': round(statistics.mean(response_times), 3) if response_times else 0,
            'min_response_time': round(min(response_times), 3) if response_times else 0,
            'max_response_time': round(max(response_times), 3) if response_times else 0,
            'median_response_time': round(statistics.median(response_times), 3) if response_times else 0
        }

        logging.info(f"Load test completed: {stats['requests_per_second']} req/s")
        return stats

    def monitor_endpoint(self, method, endpoint, interval=60, duration=300, **kwargs):
        """Endpoint monitoring (belirli süre boyunca)"""
        logging.info(f"Starting monitoring for {duration}s with {interval}s intervals")

        start_time = time.time()
        monitoring_results = []

        while time.time() - start_time < duration:
            response, result = self.make_request(method, endpoint, **kwargs)
            monitoring_results.append(result)

            if response:
                status = "✓" if response.status_code == 200 else "✗"
                print(f"{status} [{datetime.now().strftime('%H:%M:%S')}] Status: {response.status_code} - Time: {result.get('elapsed_time', 0)}s")
            else:
                print(f"✗ [{datetime.now().strftime('%H:%M:%S')}] Request failed")

            time.sleep(interval)

        # Özet istatistikler
        successful = sum(1 for r in monitoring_results if r.get('status_code') == 200)
        uptime_percentage = (successful / len(monitoring_results)) * 100 if monitoring_results else 0

        summary = {
            'total_checks': len(monitoring_results),
            'successful_checks': successful,
            'failed_checks': len(monitoring_results) - successful,
            'uptime_percentage': round(uptime_percentage, 2),
            'duration': duration
        }

        logging.info(f"Monitoring completed: {uptime_percentage:.2f}% uptime")
        return summary, monitoring_results

    def validate_response_schema(self, response_json, expected_keys):
        """Response schema validation"""
        missing_keys = []
        for key in expected_keys:
            if key not in response_json:
                missing_keys.append(key)

        if missing_keys:
            logging.warning(f"Missing keys in response: {missing_keys}")
            return False, missing_keys
        else:
            logging.info("Response schema validation passed")
            return True, []

    def batch_test_endpoints(self, test_cases):
        """Toplu endpoint testi"""
        logging.info(f"Starting batch test with {len(test_cases)} test cases")

        results = []
        for i, test_case in enumerate(test_cases, 1):
            print(f"\nTest {i}/{len(test_cases)}: {test_case.get('name', 'Unnamed')}")

            result = self.test_endpoint(
                method=test_case.get('method', 'GET'),
                endpoint=test_case.get('endpoint', '/'),
                expected_status=test_case.get('expected_status', 200),
                json=test_case.get('json'),
                params=test_case.get('params'),
                headers=test_case.get('headers')
            )

            result['test_name'] = test_case.get('name', f'Test {i}')
            results.append(result)

        # Özet
        passed = sum(1 for r in results if r.get('success', False))
        failed = len(results) - passed

        summary = {
            'total_tests': len(results),
            'passed': passed,
            'failed': failed,
            'pass_rate': round((passed / len(results)) * 100, 2) if results else 0
        }

        logging.info(f"Batch test completed: {passed}/{len(results)} passed")
        return summary, results

    def save_results(self, filename="api_test_results"):
        """Test sonuçlarını kaydet"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = f"ajan3_{filename}_{timestamp}.json"

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(self.test_results, f, indent=2, ensure_ascii=False)

        logging.info(f"Results saved to {filepath}")
        return filepath

def main():
    """Ana çalışma fonksiyonu"""
    print("=" * 60)
    print("AJAN-3: API Integration & Testing Agent")
    print("=" * 60)

    agent = APITesterAgent()

    print("\n[1] Base URL ayarla")
    print("[2] Tek endpoint test")
    print("[3] Load test")
    print("[4] Endpoint monitoring")
    print("[5] Batch test (JSON config)")
    print("[6] Bearer token ayarla")
    print("[7] API Key ayarla")
    print("[8] Test sonuçlarını kaydet")
    print("[0] Çıkış")

    while True:
        choice = input("\nSeçiminiz: ").strip()

        if choice == "0":
            print("Ajan-3 kapatılıyor...")
            break
        elif choice == "1":
            url = input("Base URL: ").strip()
            agent.set_base_url(url)
        elif choice == "2":
            method = input("Method (GET/POST/PUT/DELETE): ").strip().upper()
            endpoint = input("Endpoint: ").strip()
            expected = int(input("Expected status (default 200): ").strip() or "200")
            result = agent.test_endpoint(method, endpoint, expected)
            print(json.dumps(result, indent=2))
        elif choice == "3":
            method = input("Method: ").strip().upper()
            endpoint = input("Endpoint: ").strip()
            num = int(input("Number of requests (default 100): ").strip() or "100")
            concurrent = int(input("Concurrent workers (default 10): ").strip() or "10")
            stats = agent.load_test(method, endpoint, num, concurrent)
            print(json.dumps(stats, indent=2))
        elif choice == "4":
            method = input("Method: ").strip().upper()
            endpoint = input("Endpoint: ").strip()
            interval = int(input("Interval (seconds, default 60): ").strip() or "60")
            duration = int(input("Duration (seconds, default 300): ").strip() or "300")
            summary, _ = agent.monitor_endpoint(method, endpoint, interval, duration)
            print(json.dumps(summary, indent=2))
        elif choice == "5":
            config_file = input("JSON config file: ").strip()
            with open(config_file, 'r') as f:
                test_cases = json.load(f)
            summary, results = agent.batch_test_endpoints(test_cases)
            print(json.dumps(summary, indent=2))
        elif choice == "6":
            token = input("Bearer token: ").strip()
            agent.set_auth_bearer(token)
        elif choice == "7":
            key = input("API Key: ").strip()
            header = input("Header name (default X-API-Key): ").strip() or "X-API-Key"
            agent.set_auth_api_key(key, header)
        elif choice == "8":
            filepath = agent.save_results()
            print(f"Sonuçlar kaydedildi: {filepath}")
        else:
            print("Geçersiz seçim!")

if __name__ == "__main__":
    main()
