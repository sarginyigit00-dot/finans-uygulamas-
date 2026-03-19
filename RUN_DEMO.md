# 🚀 Ajanları Çalıştırma Kılavuzu

## ⚡ Hızlı Başlangıç

### 1. Gereksinimleri Yükleyin
```bash
cd ajanlar
pip install requests beautifulsoup4
```

### 2. Tek Bir Ajanı Çalıştırın

#### Windows PowerShell veya CMD:
```cmd
cd ajanlar
python ajan1_web_scraper.py
```

#### Git Bash veya WSL:
```bash
cd ajanlar
python3 ajan1_web_scraper.py
```

---

## 🎯 Her Ajan İçin Çalıştırma Komutları

### Ajan 1 - Web Scraper
```bash
python ajan1_web_scraper.py
```
**Test için:**
- Seçenek 3: JSON API'den veri çek
- URL: `https://jsonplaceholder.typicode.com/posts/1`

---

### Ajan 2 - File Processor
```bash
python ajan2_file_processor.py
```
**Test için:**
- Seçenek 1: Dizini tara
- Dizin: `.` (mevcut dizin)
- Uzantı: `.py`

---

### Ajan 3 - API Tester
```bash
python ajan3_api_tester.py
```
**Test için:**
- Seçenek 1: Base URL ayarla → `https://jsonplaceholder.typicode.com`
- Seçenek 2: Tek endpoint test → `/posts/1`

---

### Ajan 4 - Database Manager
```bash
python ajan4_database_manager.py
```
**Test için:**
- Seçenek 1: Veritabanına bağlan → `test.db`
- Seçenek 2: Query çalıştır → `CREATE TABLE test (id INT, name TEXT)`

---

### Ajan 5 - Report Generator
```bash
python ajan5_report_generator.py
```
**Test için:**
- Seçenek 3: Dashboard HTML oluştur

---

## 🧪 Tüm Ajanları Test Et

Otomatik test scripti ile tüm ajanları test edebilirsiniz:

```bash
python demo_test.py
```

Bu script:
- ✅ Her ajanı sırayla test eder
- ✅ Gerçek API çağrıları yapar
- ✅ Dosyalar oluşturur
- ✅ Raporlar üretir
- ✅ Sonuçları gösterir

---

## 🔧 Sorun Giderme

### Python bulunamıyor
```bash
# Python yüklü mü kontrol edin
python --version
# veya
python3 --version

# Yüklü değilse: https://www.python.org/downloads/
```

### Kütüphane eksik hatası
```bash
# Tüm gereksinimleri yükle
pip install -r requirements.txt

# veya tek tek
pip install requests
pip install beautifulsoup4
```

### "pip" bulunamıyor
```bash
# Python ile birlikte gelmeli, yoksa:
python -m ensurepip --upgrade
```

### İzin hatası (Permission denied)
```bash
# Windows: PowerShell'i yönetici olarak çalıştırın
# Linux/Mac: sudo kullanın
sudo python3 ajan1_web_scraper.py
```

---

## 📊 Manuel Test Senaryoları

### Senaryo 1: Web'den Veri Toplama
```bash
python ajan1_web_scraper.py
# Seçenek: 3
# URL: https://jsonplaceholder.typicode.com/users
```

### Senaryo 2: API Load Test
```bash
python ajan3_api_tester.py
# Seçenek: 1 → Base URL: https://jsonplaceholder.typicode.com
# Seçenek: 3 → Load test
# Requests: 50
# Concurrent: 5
```

### Senaryo 3: Dosya Dönüştürme
```bash
python ajan2_file_processor.py
# Seçenek: 3 → CSV to JSON
# CSV dosyası: test_data.csv
```

### Senaryo 4: Database Backup
```bash
python ajan4_database_manager.py
# Seçenek: 1 → Bağlan: mydata.db
# Seçenek: 7 → Backup al
```

### Senaryo 5: Rapor Oluşturma
```bash
python ajan5_report_generator.py
# Seçenek: 1 → HTML Rapor
# Başlık: "Test Raporu"
```

---

## 🎨 Launcher ile Çalıştırma (Önerilen)

Tüm ajanları tek yerden yönetmek için:

```bash
python launcher.py
```

Veya Windows'ta çift tıklayın:
```
start_launcher.bat
```

---

## 📝 Log Dosyaları

Her ajan çalıştığında otomatik log oluşturur:

```
ajan1_log_20260318.txt
ajan2_log_20260318.txt
ajan3_log_20260318.txt
ajan4_log_20260318.txt
ajan5_log_20260318.txt
```

Hata ayıklama için bu dosyaları kontrol edin.

---

## 🎯 İpuçları

1. **Önce Test Edin:** İlk kez çalıştırıyorsanız `quick_test.py` ile başlayın
2. **İnternet Gerekli:** Ajan 1 ve 3 için internet bağlantısı şart
3. **Güvenli Test:** Ajan 4 ile çalışırken önemli veritabanlarınızı yedekleyin
4. **Raporları Kontrol Edin:** Ajan 5, `reports/` klasöründe dosyalar oluşturur

---

## ✅ Kontrol Listesi

- [ ] Python 3.7+ yüklü
- [ ] pip çalışıyor
- [ ] requirements.txt yüklendi
- [ ] İnternet bağlantısı var
- [ ] En az bir ajan test edildi

---

## 🎉 Başarılı!

Artık tüm ajanlar kullanıma hazır. Her biri bağımsız çalışır ve farklı görevler için optimize edilmiştir.

**Sorularınız için:** README.md ve QUICKSTART.md dosyalarını inceleyin.
