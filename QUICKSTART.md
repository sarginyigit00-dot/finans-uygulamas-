# 🚀 Hızlı Başlangıç Kılavuzu

5 dakikada ajanları çalıştırmaya başlayın!

## 📋 Adım 1: Gereksinimleri Yükleyin

```bash
pip install -r requirements.txt
```

## 🎯 Adım 2: Launcher'ı Başlatın

### Windows'ta:
```bash
start_launcher.bat
```

### veya Manuel:
```bash
python launcher.py
```

## 🤖 Adım 3: Bir Ajan Seçin

Launcher menüsünden 1-5 arası bir sayı girin:

- **1** → Web Scraping (🕷️)
- **2** → File Processing (📁)
- **3** → API Testing (🔌)
- **4** → Database Management (🗄️)
- **5** → Report Generation (📊)

## ⚡ Hızlı Test Örnekleri

### Ajan 1 - Web Scraper
```bash
python ajan1_web_scraper.py
# Seçenek 2: URL'den metin çıkar
# URL: https://example.com
```

### Ajan 2 - File Processor
```bash
python ajan2_file_processor.py
# Seçenek 1: Dizini tara
# Dizin: . (mevcut dizin)
```

### Ajan 3 - API Tester
```bash
python ajan3_api_tester.py
# Seçenek 1: Base URL ayarla
# URL: https://jsonplaceholder.typicode.com
# Seçenek 2: Tek endpoint test
# Endpoint: /posts/1
```

### Ajan 4 - Database Manager
```bash
python ajan4_database_manager.py
# Seçenek 1: Veritabanına bağlan
# DB Path: test.db
# Seçenek 3: Tabloları listele
```

### Ajan 5 - Report Generator
```bash
python ajan5_report_generator.py
# Seçenek 3: Dashboard HTML oluştur
```

## 📊 Dosya Yapısı

```
ajanlar/
├── ajan1_web_scraper.py          (215 satır)
├── ajan2_file_processor.py       (300 satır)
├── ajan3_api_tester.py           (318 satır)
├── ajan4_database_manager.py     (370 satır)
├── ajan5_report_generator.py     (547 satır)
├── launcher.py                    (197 satır)
├── start_launcher.bat             (Windows başlatıcı)
├── requirements.txt               (Gerekli kütüphaneler)
├── README.md                      (Detaylı dokümantasyon)
└── QUICKSTART.md                  (Bu dosya)
```

**Toplam:** ~1,950 satır kod!

## 🎨 Her Ajanın Öne Çıkan Özellikleri

| Ajan | Ana Özellik | Log Dosyası |
|------|-------------|-------------|
| Ajan 1 | Rate limiting + Retry | ajan1_log_*.txt |
| Ajan 2 | Batch processing | ajan2_log_*.txt |
| Ajan 3 | Load testing | ajan3_log_*.txt |
| Ajan 4 | Auto backup + MD5 | ajan4_log_*.txt |
| Ajan 5 | HTML + Dashboard | ajan5_log_*.txt |

## 💡 İpuçları

1. **Her ajan bağımsız çalışır** - İstediğiniz ajanı ayrı ayrı çalıştırabilirsiniz
2. **Log dosyalarını kontrol edin** - Hata ayıklama için çok yararlı
3. **Özelleştirin** - Python kodunu ihtiyacınıza göre değiştirebilirsiniz
4. **Kombine edin** - Ajanları pipeline olarak kullanabilirsiniz

## 🔗 Pipeline Örnekleri

### Örnek 1: Web → Dosya → Rapor
```
Ajan 1 (Web'den veri) → Ajan 2 (CSV işle) → Ajan 5 (Rapor oluştur)
```

### Örnek 2: API → Database → Rapor
```
Ajan 3 (API test) → Ajan 4 (DB kaydet) → Ajan 5 (Dashboard)
```

### Örnek 3: Dosya → Database → Backup
```
Ajan 2 (CSV oku) → Ajan 4 (DB import) → Ajan 4 (Backup al)
```

## ❓ Sorun Giderme

### Python bulunamadı
```bash
# Python yüklü mü kontrol edin
python --version

# Yüklü değilse: https://www.python.org/downloads/
```

### Kütüphane eksik
```bash
pip install requests beautifulsoup4
```

### İzin hatası
```bash
# Windows'ta admin olarak çalıştırın
# Linux/Mac'te: sudo python ...
```

## 🎓 Öğrenme Kaynakları

- **Detaylı Dokümantasyon:** README.md dosyasını okuyun
- **Kod İnceleme:** Her ajanın kodunu açıp inceleyin
- **Log Dosyaları:** Ajanların nasıl çalıştığını görün
- **Özelleştirme:** Kendi özelliklerinizi ekleyin

## ✅ Kontrol Listesi

- [ ] Python yüklü (3.7+)
- [ ] requirements.txt yüklendi
- [ ] Launcher çalışıyor
- [ ] En az bir ajan test edildi
- [ ] Log dosyaları oluşturuldu
- [ ] README.md okundu

## 🎉 Başarılı Kullanımlar!

Artık 5 güçlü ajanla çalışmaya hazırsınız. Her biri farklı bir görev için optimize edilmiş ve profesyonel kodlanmıştır.

**Oluşturulma:** 2026-03-18
**Toplam Kod:** 1,947 satır
**Ajanlar:** 5 adet
**Diller:** Python 3.7+
