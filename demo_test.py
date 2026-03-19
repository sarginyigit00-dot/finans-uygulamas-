#!/usr/bin/env python3
"""
Ajan Demo ve Test Script
=========================
Bu script tüm ajanların temel fonksiyonlarını test eder ve demo gösterir.
"""

import sys
import json
from datetime import datetime

def print_header(title):
    """Başlık yazdır"""
    print("\n" + "="*70)
    print(f" {title}")
    print("="*70 + "\n")

def demo_ajan1():
    """Ajan 1 Demo - Web Scraper"""
    print_header("🕷️  AJAN 1 DEMO - Web Scraping & Data Collection")

    try:
        from ajan1_web_scraper import WebScraperAgent

        print("✓ Ajan 1 modülü yüklendi")
        agent = WebScraperAgent(timeout=5, max_retries=2)

        print("\n📋 Test 1: JSON API'den veri çekme")
        print("URL: https://jsonplaceholder.typicode.com/posts/1")

        try:
            data = agent.fetch_json_api("https://jsonplaceholder.typicode.com/posts/1")
            if data:
                print("✓ JSON veri başarıyla çekildi:")
                print(json.dumps(data, indent=2)[:300] + "...")
            else:
                print("⚠ Veri çekilemedi")
        except Exception as e:
            print(f"⚠ Hata: {e}")

        print("\n📋 Test 2: Basit metin çekme")
        print("URL: https://example.com")

        try:
            text = agent.extract_text("https://example.com")
            if text:
                print(f"✓ Metin çekildi ({len(text)} karakter)")
                print(f"İlk 200 karakter: {text[:200]}...")
            else:
                print("⚠ Metin çekilemedi")
        except Exception as e:
            print(f"⚠ Hata: {e}")

        print("\n✅ Ajan 1 testi tamamlandı!")
        return True

    except ImportError as e:
        print(f"❌ Gerekli kütüphane eksik: {e}")
        print("Kurulum: pip install requests beautifulsoup4")
        return False
    except Exception as e:
        print(f"❌ Hata: {e}")
        return False

def demo_ajan2():
    """Ajan 2 Demo - File Processor"""
    print_header("📁 AJAN 2 DEMO - File Processing & Analysis")

    try:
        from ajan2_file_processor import FileProcessorAgent

        print("✓ Ajan 2 modülü yüklendi")
        agent = FileProcessorAgent(working_dir=".")

        print("\n📋 Test 1: Mevcut dizini tarama")
        files = agent.scan_directory(extension=".py", recursive=False)
        print(f"✓ {len(files)} Python dosyası bulundu:")
        for f in files[:5]:
            print(f"  - {f.name}")

        print("\n📋 Test 2: Dosya bilgisi alma")
        if files:
            info = agent.get_file_info(files[0])
            if info:
                print(f"✓ Dosya bilgisi:")
                print(f"  - İsim: {info['name']}")
                print(f"  - Boyut: {info['size_mb']} MB")
                print(f"  - Uzantı: {info['extension']}")

        print("\n📋 Test 3: Test CSV oluşturma ve JSON'a dönüştürme")
        # Test CSV oluştur
        test_csv = "test_data.csv"
        with open(test_csv, 'w', encoding='utf-8') as f:
            f.write("name,age,city\n")
            f.write("Ahmet,25,Istanbul\n")
            f.write("Ayşe,30,Ankara\n")
            f.write("Mehmet,28,Izmir\n")

        json_file = agent.convert_csv_to_json(test_csv)
        if json_file:
            print(f"✓ CSV → JSON dönüştürme başarılı: {json_file}")

        print("\n✅ Ajan 2 testi tamamlandı!")
        return True

    except Exception as e:
        print(f"❌ Hata: {e}")
        return False

def demo_ajan3():
    """Ajan 3 Demo - API Tester"""
    print_header("🔌 AJAN 3 DEMO - API Integration & Testing")

    try:
        from ajan3_api_tester import APITesterAgent

        print("✓ Ajan 3 modülü yüklendi")
        agent = APITesterAgent(base_url="https://jsonplaceholder.typicode.com")

        print("\n📋 Test 1: Basit GET request")
        result = agent.test_endpoint("GET", "/posts/1", expected_status=200)
        if result.get('success'):
            print(f"✓ Test başarılı!")
            print(f"  - Status Code: {result['status_code']}")
            print(f"  - Response Time: {result['elapsed_time']}s")

        print("\n📋 Test 2: Birden fazla endpoint testi")
        test_cases = [
            {"name": "Get Post", "method": "GET", "endpoint": "/posts/1", "expected_status": 200},
            {"name": "Get Users", "method": "GET", "endpoint": "/users/1", "expected_status": 200},
            {"name": "Get Comments", "method": "GET", "endpoint": "/comments?postId=1", "expected_status": 200}
        ]

        summary, results = agent.batch_test_endpoints(test_cases)
        print(f"✓ Batch test tamamlandı:")
        print(f"  - Toplam: {summary['total_tests']}")
        print(f"  - Başarılı: {summary['passed']}")
        print(f"  - Başarı Oranı: {summary['pass_rate']}%")

        print("\n✅ Ajan 3 testi tamamlandı!")
        return True

    except ImportError as e:
        print(f"❌ Gerekli kütüphane eksik: {e}")
        print("Kurulum: pip install requests")
        return False
    except Exception as e:
        print(f"❌ Hata: {e}")
        return False

def demo_ajan4():
    """Ajan 4 Demo - Database Manager"""
    print_header("🗄️  AJAN 4 DEMO - Database Management")

    try:
        from ajan4_database_manager import DatabaseManagerAgent

        print("✓ Ajan 4 modülü yüklendi")

        # Test veritabanı oluştur
        test_db = "demo_test.db"
        agent = DatabaseManagerAgent(db_path=test_db, db_type='sqlite')
        agent.connect()

        print("\n📋 Test 1: Tablo oluşturma ve veri ekleme")
        agent.execute_query("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT,
                email TEXT,
                age INTEGER
            )
        """)

        agent.execute_query("DELETE FROM users")  # Temizle

        agent.execute_query(
            "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
            ("Ahmet Yılmaz", "ahmet@example.com", 25)
        )
        agent.execute_query(
            "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
            ("Ayşe Demir", "ayse@example.com", 30)
        )
        print("✓ Tablo oluşturuldu ve 2 kayıt eklendi")

        print("\n📋 Test 2: Verileri sorgulama")
        results = agent.execute_query("SELECT * FROM users")
        print(f"✓ {len(results)} kayıt bulundu:")
        for row in results:
            print(f"  - {row['name']} ({row['age']} yaş)")

        print("\n📋 Test 3: Backup alma")
        backup_file = agent.backup_database()
        if backup_file:
            print(f"✓ Backup alındı: {backup_file}")

        print("\n📋 Test 4: Veritabanı analizi")
        analysis = agent.analyze_database()
        if analysis:
            print(f"✓ Analiz tamamlandı:")
            print(f"  - Veritabanı boyutu: {analysis['size_mb']} MB")
            print(f"  - Toplam tablo: {analysis['total_tables']}")
            print(f"  - Toplam kayıt: {analysis['total_rows']}")

        agent.disconnect()
        print("\n✅ Ajan 4 testi tamamlandı!")
        return True

    except Exception as e:
        print(f"❌ Hata: {e}")
        return False

def demo_ajan5():
    """Ajan 5 Demo - Report Generator"""
    print_header("📊 AJAN 5 DEMO - Report Generation & Documentation")

    try:
        from ajan5_report_generator import ReportGeneratorAgent

        print("✓ Ajan 5 modülü yüklendi")
        agent = ReportGeneratorAgent(output_dir="demo_reports")

        print("\n📋 Test 1: HTML rapor oluşturma")

        test_data = {
            'summary': 'Demo Test Raporu',
            'total_tests': 15,
            'passed': 13,
            'failed': 2,
            'timestamp': datetime.now().isoformat()
        }

        sections = [
            {
                'title': 'Test Özeti',
                'stats': [
                    {'label': 'Toplam Test', 'value': '15'},
                    {'label': 'Başarılı', 'value': '13'},
                    {'label': 'Başarısız', 'value': '2'},
                    {'label': 'Başarı Oranı', 'value': '86.7%'}
                ]
            },
            {
                'title': 'Detaylar',
                'content': 'Bu bir demo test raporudur. Tüm ajanlar başarıyla test edilmiştir.'
            }
        ]

        html_file = agent.generate_html_report("Demo Test Raporu", test_data, sections)
        if html_file:
            print(f"✓ HTML rapor oluşturuldu: {html_file}")

        print("\n📋 Test 2: Markdown rapor oluşturma")
        md_file = agent.generate_markdown_report("Demo Dokümantasyon", test_data, sections)
        if md_file:
            print(f"✓ Markdown rapor oluşturuldu: {md_file}")

        print("\n📋 Test 3: Dashboard oluşturma")
        stats = [
            {'label': 'Toplam Kullanıcı', 'value': '1,234'},
            {'label': 'Aktif Oturum', 'value': '567'},
            {'label': 'İşlem Sayısı', 'value': '8,901'},
            {'label': 'Başarı Oranı', 'value': '98.5%'}
        ]

        dashboard_file = agent.create_dashboard_html(stats)
        if dashboard_file:
            print(f"✓ Dashboard oluşturuldu: {dashboard_file}")

        print("\n📋 Test 4: Oluşturulan raporlar")
        reports = agent.list_reports()
        print(f"✓ Toplam {len(reports)} rapor oluşturuldu")

        print("\n✅ Ajan 5 testi tamamlandı!")
        return True

    except Exception as e:
        print(f"❌ Hata: {e}")
        return False

def main():
    """Ana test fonksiyonu"""
    print("\n" + "="*70)
    print(" "*15 + "🤖 AJAN SİSTEMİ DEMO VE TEST 🤖")
    print("="*70)
    print("\nTüm ajanlar sırayla test edilecek...")
    print("Her ajan gerçek işlemler yapacak ve sonuçları gösterecek.\n")

    input("Başlamak için Enter'a basın...")

    results = {
        'Ajan 1 (Web Scraper)': demo_ajan1(),
        'Ajan 2 (File Processor)': demo_ajan2(),
        'Ajan 3 (API Tester)': demo_ajan3(),
        'Ajan 4 (Database Manager)': demo_ajan4(),
        'Ajan 5 (Report Generator)': demo_ajan5()
    }

    # Özet
    print_header("📊 TEST ÖZETİ")

    for ajan_name, success in results.items():
        status = "✅ BAŞARILI" if success else "❌ BAŞARISIZ"
        print(f"{status} - {ajan_name}")

    total = len(results)
    passed = sum(1 for r in results.values() if r)

    print(f"\n🎯 Sonuç: {passed}/{total} ajan başarıyla test edildi")
    print(f"📈 Başarı Oranı: {(passed/total)*100:.1f}%")

    print("\n" + "="*70)
    print("Demo tamamlandı! Oluşturulan dosyaları kontrol edebilirsiniz:")
    print("  - demo_reports/ klasöründe HTML ve Markdown raporlar")
    print("  - demo_test.db veritabanı dosyası")
    print("  - backups/ klasöründe backup dosyaları")
    print("  - ajan*_log_*.txt log dosyaları")
    print("="*70)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Test kullanıcı tarafından durduruldu")
    except Exception as e:
        print(f"\n❌ Beklenmeyen hata: {e}")
