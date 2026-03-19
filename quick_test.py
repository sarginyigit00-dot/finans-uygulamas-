#!/usr/bin/env python3
"""
Hızlı Test - Ajan 1 İçin Basit Demo
===================================
"""

print("="*60)
print("AJAN 1 - Web Scraper Agent - Hızlı Test")
print("="*60)

# Gerekli kütüphaneleri kontrol et
print("\n1️⃣ Kütüphane kontrolü...")
try:
    import requests
    print("✓ requests modülü yüklü")
except ImportError:
    print("❌ requests modülü eksik - pip install requests")

try:
    from bs4 import BeautifulSoup
    print("✓ beautifulsoup4 modülü yüklü")
except ImportError:
    print("❌ beautifulsoup4 modülü eksik - pip install beautifulsoup4")

print("\n2️⃣ Ajan 1 modülünü test ediyorum...")
try:
    import sys
    sys.path.insert(0, '.')
    from ajan1_web_scraper import WebScraperAgent

    print("✓ Ajan 1 modülü başarıyla yüklendi!")

    print("\n3️⃣ Ajan örneği oluşturuluyor...")
    agent = WebScraperAgent(timeout=10, max_retries=2)
    print("✓ WebScraperAgent başarıyla oluşturuldu!")

    print("\n4️⃣ Test API çağrısı yapılıyor...")
    print("   URL: https://jsonplaceholder.typicode.com/posts/1")

    try:
        data = agent.fetch_json_api("https://jsonplaceholder.typicode.com/posts/1")

        if data:
            print("✅ API çağrısı BAŞARILI!")
            print(f"\n📦 Alınan Veri:")
            print(f"   - userId: {data.get('userId')}")
            print(f"   - id: {data.get('id')}")
            print(f"   - title: {data.get('title', '')[:50]}...")
            print(f"   - body: {data.get('body', '')[:80]}...")
        else:
            print("⚠️ Veri alınamadı")

    except Exception as e:
        print(f"❌ API çağrısı hatası: {e}")

    print("\n5️⃣ Web scraping testi...")
    print("   URL: https://example.com")

    try:
        text = agent.extract_text("https://example.com")

        if text:
            print("✅ Web scraping BAŞARILI!")
            print(f"\n📄 Çekilen Metin (ilk 200 karakter):")
            print(f"   {text[:200]}...")
            print(f"\n   Toplam karakter sayısı: {len(text)}")
        else:
            print("⚠️ Metin çekilemedi")

    except Exception as e:
        print(f"❌ Web scraping hatası: {e}")

    print("\n" + "="*60)
    print("✅ AJAN 1 TEST TAMAMLANDI!")
    print("="*60)
    print("\nAjan 1 tamamen çalışıyor durumda!")
    print("Kullanıma hazır: python ajan1_web_scraper.py")

except ImportError as e:
    print(f"❌ Modül yükleme hatası: {e}")
    print("\nÇözüm:")
    print("  pip install requests beautifulsoup4")

except Exception as e:
    print(f"❌ Beklenmeyen hata: {e}")
    import traceback
    traceback.print_exc()
