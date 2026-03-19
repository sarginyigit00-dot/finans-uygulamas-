#!/usr/bin/env python3
"""
Ajan Launcher - Tüm Ajanları Tek Yerden Başlatma
================================================
Bu script ile tüm ajanları tek bir yerden başlatabilirsiniz.
"""

import sys
import os
from pathlib import Path

def print_banner():
    """Ana banner'ı göster"""
    print("\n" + "="*70)
    print(" " * 20 + "🤖 AJAN LAUNCHER 🤖")
    print("="*70)
    print("\nBeş farklı özelleşmiş Python ajanı tek yerden yönetin!")
    print()

def print_agents():
    """Ajan listesini göster"""
    agents = [
        {
            'num': 1,
            'name': 'Web Scraping & Data Collection',
            'icon': '🕷️',
            'file': 'ajan1_web_scraper.py',
            'desc': 'Web sitelerinden veri toplama, API çağırma, scraping'
        },
        {
            'num': 2,
            'name': 'File Processing & Analysis',
            'icon': '📁',
            'file': 'ajan2_file_processor.py',
            'desc': 'Dosya işleme, format dönüştürme, analiz'
        },
        {
            'num': 3,
            'name': 'API Integration & Testing',
            'icon': '🔌',
            'file': 'ajan3_api_tester.py',
            'desc': 'API testi, load testing, monitoring'
        },
        {
            'num': 4,
            'name': 'Database Management',
            'icon': '🗄️',
            'file': 'ajan4_database_manager.py',
            'desc': 'Veritabanı yönetimi, backup, query'
        },
        {
            'num': 5,
            'name': 'Report Generation & Documentation',
            'icon': '📊',
            'file': 'ajan5_report_generator.py',
            'desc': 'Rapor oluşturma, dashboard, dokümantasyon'
        }
    ]

    print("MEVCUT AJANLAR:")
    print("-" * 70)

    for agent in agents:
        print(f"\n[{agent['num']}] {agent['icon']} {agent['name']}")
        print(f"    Dosya: {agent['file']}")
        print(f"    İşlev: {agent['desc']}")

    print("\n" + "-" * 70)
    print("\n[R] README'yi Göster")
    print("[H] Yardım")
    print("[0] Çıkış")
    print()

def show_readme():
    """README dosyasını göster"""
    readme_path = Path(__file__).parent / "README.md"
    if readme_path.exists():
        with open(readme_path, 'r', encoding='utf-8') as f:
            content = f.read()
            print("\n" + "="*70)
            print(content[:2000])  # İlk 2000 karakter
            print("\n... (Tamamını okumak için README.md dosyasını açın)")
            print("="*70)
    else:
        print("❌ README.md dosyası bulunamadı!")

def show_help():
    """Yardım mesajını göster"""
    print("\n" + "="*70)
    print("YARDIM")
    print("="*70)
    print("""
Bu launcher ile 5 farklı ajanı çalıştırabilirsiniz:

1. Web Scraping Agent - Web'den veri toplama
2. File Processor Agent - Dosya işleme ve analiz
3. API Tester Agent - API test ve monitoring
4. Database Manager Agent - Veritabanı yönetimi
5. Report Generator Agent - Rapor oluşturma

Kullanım:
- Çalıştırmak istediğiniz ajanın numarasını girin (1-5)
- Her ajan kendi menüsü ile açılacaktır
- Ajanı kapatmak için ilgili menüden çıkış yapın

Gereksinimler:
- Python 3.7+
- pip install -r requirements.txt

Daha fazla bilgi için:
- README.md dosyasını okuyun
- Log dosyalarını kontrol edin (ajan1_log_*.txt, vb.)
    """)
    print("="*70)

def launch_agent(agent_num):
    """Belirtilen ajanı başlat"""
    agents_map = {
        '1': 'ajan1_web_scraper.py',
        '2': 'ajan2_file_processor.py',
        '3': 'ajan3_api_tester.py',
        '4': 'ajan4_database_manager.py',
        '5': 'ajan5_report_generator.py'
    }

    if agent_num not in agents_map:
        print("❌ Geçersiz ajan numarası!")
        return

    agent_file = Path(__file__).parent / agents_map[agent_num]

    if not agent_file.exists():
        print(f"❌ Ajan dosyası bulunamadı: {agent_file}")
        return

    print(f"\n🚀 Ajan-{agent_num} başlatılıyor...\n")
    print("="*70)

    # Ajanı çalıştır
    try:
        os.system(f'python "{agent_file}"')
    except KeyboardInterrupt:
        print("\n\n⚠️ Ajan kullanıcı tarafından durduruldu")
    except Exception as e:
        print(f"\n❌ Hata: {e}")

def check_requirements():
    """Gerekli kütüphaneleri kontrol et"""
    try:
        import requests
        import bs4
        return True
    except ImportError:
        print("\n⚠️ UYARI: Bazı gerekli kütüphaneler eksik!")
        print("Kurulum için: pip install -r requirements.txt")
        print()
        choice = input("Devam etmek istiyor musunuz? (e/h): ").strip().lower()
        return choice == 'e'

def main():
    """Ana program"""
    print_banner()

    # Gereksinimleri kontrol et
    if not check_requirements():
        return

    while True:
        print_agents()

        try:
            choice = input("Seçiminiz: ").strip().upper()

            if choice == '0':
                print("\n👋 Görüşmek üzere!")
                break
            elif choice == 'R':
                show_readme()
                input("\nDevam etmek için Enter'a basın...")
            elif choice == 'H':
                show_help()
                input("\nDevam etmek için Enter'a basın...")
            elif choice in ['1', '2', '3', '4', '5']:
                launch_agent(choice)
                input("\nAna menüye dönmek için Enter'a basın...")
            else:
                print("❌ Geçersiz seçim! Lütfen 1-5 arası bir sayı, R, H veya 0 girin.")

        except KeyboardInterrupt:
            print("\n\n👋 Program sonlandırılıyor...")
            break
        except Exception as e:
            print(f"\n❌ Beklenmeyen hata: {e}")
            input("\nDevam etmek için Enter'a basın...")

if __name__ == "__main__":
    main()
