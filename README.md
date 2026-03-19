# Ajanlar - Özelleşmiş Python Ajanları

Bu klasörde 5 farklı özelleşmiş Python ajanı bulunmaktadır. Her bir ajan farklı bir görevi yerine getirmek için tasarlanmıştır.

## 📋 Ajan Listesi

### 🕷️ Ajan 1 - Web Scraping & Data Collection Agent
**Dosya:** `ajan1_web_scraper.py`

**Yetenekler:**
- Web sitelerinden veri toplama
- HTML parse etme ve link çıkarma
- JSON/XML API'lerden veri çekme
- HTML tablolarını scrape etme
- Rate limiting ve retry mekanizmaları
- CSV formatında veri kaydetme

**Kullanım:**
```bash
python ajan1_web_scraper.py
```

**Örnek İşlemler:**
- URL'den tüm linkleri çıkarma
- Web sayfasından metin çıkarma
- JSON API'den veri çekme
- HTML tablolarını CSV'ye dönüştürme

---

### 📁 Ajan 2 - File Processing & Analysis Agent
**Dosya:** `ajan2_file_processor.py`

**Yetenekler:**
- Toplu dosya işleme (batch processing)
- Format dönüştürme (CSV ↔ JSON)
- Dosya analizi ve istatistikler
- Metin madenciliği ve arama
- Toplu dosya yeniden adlandırma
- Dosya birleştirme

**Kullanım:**
```bash
python ajan2_file_processor.py
```

**Örnek İşlemler:**
- Dizin tarama ve dosya listeleme
- CSV → JSON veya JSON → CSV dönüştürme
- Metin dosyası analizi (kelime sayısı, en çok kullanılan kelimeler)
- Regex ile dosyalarda arama
- Toplu yeniden adlandırma

---

### 🔌 Ajan 3 - API Integration & Testing Agent
**Dosya:** `ajan3_api_tester.py`

**Yetenekler:**
- REST API testi
- Load testing (yük testi)
- API endpoint monitoring
- Response validation
- Authentication (Bearer, API Key, OAuth)
- Toplu endpoint testi

**Kullanım:**
```bash
python ajan3_api_tester.py
```

**Örnek İşlemler:**
- Tek endpoint test etme
- Load test (100+ request)
- Endpoint monitoring (uptime kontrolü)
- Bearer token veya API key ile authentication
- Test sonuçlarını JSON'a kaydetme

---

### 🗄️ Ajan 4 - Database Management Agent
**Dosya:** `ajan4_database_manager.py`

**Yetenekler:**
- SQLite veritabanı yönetimi
- Otomatik backup ve restore
- Query execution ve optimization
- Tablo → CSV export
- CSV → Tablo import
- Veritabanı analizi

**Kullanım:**
```bash
python ajan4_database_manager.py
```

**Örnek İşlemler:**
- SQL query çalıştırma
- Tabloları listeleme ve şema görüntüleme
- Otomatik backup alma (MD5 checksum ile)
- CSV verilerini tabloya import etme
- Veritabanı optimize etme (VACUUM, ANALYZE)

---

### 📊 Ajan 5 - Report Generation & Documentation Agent
**Dosya:** `ajan5_report_generator.py`

**Yetenekler:**
- HTML rapor oluşturma (profesyonel tasarım)
- Markdown rapor oluşturma
- Dashboard HTML oluşturma
- CSV rapor oluşturma
- Özet rapor oluşturma
- Template-based reporting

**Kullanım:**
```bash
python ajan5_report_generator.py
```

**Örnek İşlemler:**
- HTML rapor oluşturma (grafikler, tablolar, istatistikler)
- Markdown dokümantasyon oluşturma
- Analytics dashboard oluşturma
- Birden fazla kaynaktan özet rapor oluşturma
- Oluşturulan raporları listeleme

---

## 🚀 Hızlı Başlangıç

### Gerekli Kütüphaneler

Ajanları çalıştırmadan önce gerekli Python kütüphanelerini yükleyin:

```bash
pip install requests beautifulsoup4
```

### Temel Kullanım

Her ajanı ayrı ayrı çalıştırabilirsiniz:

```bash
# Ajan 1'i çalıştır
python ajanlar/ajan1_web_scraper.py

# Ajan 2'yi çalıştır
python ajanlar/ajan2_file_processor.py

# Ajan 3'ü çalıştır
python ajanlar/ajan3_api_tester.py

# Ajan 4'ü çalıştır
python ajanlar/ajan4_database_manager.py

# Ajan 5'i çalıştır
python ajanlar/ajan5_report_generator.py
```

Her ajan interaktif menü ile çalışır. Çalıştırdığınızda size seçenekler sunulacaktır.

---

## 📝 Log Dosyaları

Her ajan çalıştırıldığında otomatik olarak log dosyası oluşturur:

- `ajan1_log_YYYYMMDD.txt` - Ajan 1 logları
- `ajan2_log_YYYYMMDD.txt` - Ajan 2 logları
- `ajan3_log_YYYYMMDD.txt` - Ajan 3 logları
- `ajan4_log_YYYYMMDD.txt` - Ajan 4 logları
- `ajan5_log_YYYYMMDD.txt` - Ajan 5 logları

---

## 🎯 Kullanım Senaryoları

### Senaryo 1: Web'den Veri Toplama ve Raporlama
1. **Ajan 1** ile web sitesinden veri topla
2. **Ajan 2** ile verileri işle ve dönüştür
3. **Ajan 5** ile HTML rapor oluştur

### Senaryo 2: API Testi ve Monitoring
1. **Ajan 3** ile API endpoint'lerini test et
2. **Ajan 3** ile load test yap
3. **Ajan 5** ile test sonuçlarından rapor oluştur

### Senaryo 3: Dosya İşleme ve Veritabanı
1. **Ajan 2** ile CSV dosyalarını tara
2. **Ajan 4** ile CSV'leri veritabanına aktar
3. **Ajan 4** ile otomatik backup al
4. **Ajan 5** ile özet rapor oluştur

### Senaryo 4: Veri Analizi Pipeline
1. **Ajan 1** ile API'den veri çek
2. **Ajan 2** ile verileri analiz et
3. **Ajan 4** ile verileri veritabanına kaydet
4. **Ajan 5** ile dashboard oluştur

---

## 🛠️ Özelleştirme

Her ajan Python kodu olarak yazıldığı için kolayca özelleştirebilirsiniz:

- Yeni fonksiyonlar ekleyebilirsiniz
- Mevcut fonksiyonları değiştirebilirsiniz
- Kendi class'larınızı oluşturabilirsiniz
- Diğer Python kütüphaneleriyle entegre edebilirsiniz

---

## 📌 Önemli Notlar

1. **Web Scraping (Ajan 1):** Hedef web sitesinin robots.txt ve kullanım koşullarına dikkat edin
2. **API Testing (Ajan 3):** Rate limiting'e dikkat edin, fazla istek göndermeyin
3. **Database (Ajan 4):** Önemli veritabanlarını değiştirmeden önce mutlaka backup alın
4. **File Processing (Ajan 2):** Toplu işlemlerden önce test edin
5. **Reports (Ajan 5):** Oluşturulan raporlar `reports/` klasöründe saklanır

---

## 🐛 Hata Ayıklama

Hata aldığınızda:
1. İlgili ajanın log dosyasını kontrol edin
2. Python ve kütüphane versiyonlarınızı kontrol edin
3. İnternet bağlantınızı kontrol edin (Ajan 1 ve 3 için)
4. Dosya izinlerini kontrol edin

---

## 📧 İletişim

Bu ajanlar Claude Code tarafından oluşturulmuştur. Her ajan bağımsız olarak çalışır ve farklı görevler için optimize edilmiştir.

**Oluşturulma Tarihi:** {datetime.now().strftime('%d/%m/%Y')}

---

## 🎉 Başarılı Kullanımlar!

Bu ajanları kullanarak verimliliğinizi artırabilir, otomasyonlarınızı geliştirebilir ve projelerinizi hızlandırabilirsiniz.
