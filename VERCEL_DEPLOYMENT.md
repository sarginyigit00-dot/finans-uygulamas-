# 🚀 Vercel Deployment Guide - Ajan Sistemi API

Bu rehber Ajan Sistemi'ni Vercel'e deploy etmek için adım adım talimatlar içerir.

---

## 📋 Önkoşullar

- ✅ GitHub hesabı
- ✅ Vercel hesabı (ücretsiz: https://vercel.com)
- ✅ Git kurulu

---

## 🎯 Adım 1: GitHub'a Yükle

### 1.1 Git Repository Oluştur

```bash
cd "c:\Users\PC\Documents\Yeni klasör\ajanlar"

# Git repository başlat
git init

# .gitignore oluştur (zaten mevcut)
# .vercelignore oluştur (zaten mevcut)

# Dosyaları ekle
git add .

# İlk commit
git commit -m "Initial commit: Ajan Sistemi API"
```

### 1.2 GitHub'a Push

```bash
# GitHub'da yeni bir repository oluşturun (örn: ajan-sistemi-api)
# Sonra:

git remote add origin https://github.com/KULLANICI_ADINIZ/ajan-sistemi-api.git
git branch -M main
git push -u origin main
```

---

## 🌐 Adım 2: Vercel'e Deploy

### 2.1 Vercel'e Giriş

1. https://vercel.com adresine gidin
2. "Sign Up" ile GitHub hesabınızla giriş yapın

### 2.2 Yeni Proje Oluştur

1. Dashboard'da **"Add New..."** → **"Project"** tıklayın
2. GitHub repository'nizi seçin (**ajan-sistemi-api**)
3. **"Import"** tıklayın

### 2.3 Proje Ayarları

#### Framework Preset
- **Framework:** `Other`

#### Build & Development Settings
- **Build Command:** Boş bırakın (Python için gerekli değil)
- **Output Directory:** Boş bırakın
- **Install Command:** `pip install -r requirements.txt`

#### Root Directory
- `.` (root) olarak bırakın

### 2.4 Environment Variables (Opsiyonel)

**Add Environment Variables** bölümünde:

```
FLASK_ENV = production
DEBUG = False
CORS_ORIGINS = *
```

### 2.5 Deploy

**"Deploy"** butonuna tıklayın!

⏱️ Deployment ~2-3 dakika sürer.

---

## ✅ Adım 3: Test Edin

Deployment tamamlandıktan sonra Vercel size bir URL verecek:

```
https://ajan-sistemi-api.vercel.app
```

### Test API Endpoints:

```bash
# Health check
curl https://ajan-sistemi-api.vercel.app/api/health

# List agents
curl https://ajan-sistemi-api.vercel.app/api/agents

# Test Ajan 1
curl -X POST https://ajan-sistemi-api.vercel.app/api/agents/ajan1/execute \
  -H "Content-Type: application/json" \
  -d '{"action": "fetch_json", "url": "https://jsonplaceholder.typicode.com/posts/1"}'
```

---

## 📝 API Kullanımı

### Base URL
```
https://your-project.vercel.app
```

### Endpoints

#### 1. Health Check
```bash
GET /api/health
```

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2026-03-18T...",
  "agents_available": 5
}
```

---

#### 2. List All Agents
```bash
GET /api/agents
```

**Response:**
```json
{
  "agents": {
    "ajan1": {
      "name": "Web Scraper & Data Collection",
      "description": "Web scraping, API calls, data extraction",
      "icon": "🕷️"
    },
    ...
  }
}
```

---

#### 3. Execute Ajan 1 - Web Scraper
```bash
POST /api/agents/ajan1/execute
Content-Type: application/json

{
  "action": "fetch_json",
  "url": "https://jsonplaceholder.typicode.com/posts/1"
}
```

**Actions:**
- `fetch_json` - Fetch JSON from API
- `extract_links` - Extract all links from webpage
- `extract_text` - Extract text content

---

#### 4. Execute Ajan 2 - File Processor
```bash
POST /api/agents/ajan2/execute
Content-Type: application/json

{
  "action": "scan_directory",
  "path": ".",
  "extension": ".py"
}
```

**Actions:**
- `scan_directory` - Scan directory for files
- `analyze_text` - Analyze text file
- `convert_csv_to_json` - Convert CSV to JSON

---

#### 5. Execute Ajan 3 - API Tester
```bash
POST /api/agents/ajan3/execute
Content-Type: application/json

{
  "action": "test_endpoint",
  "base_url": "https://jsonplaceholder.typicode.com",
  "method": "GET",
  "endpoint": "/posts/1"
}
```

**Actions:**
- `test_endpoint` - Test single endpoint
- `load_test` - Perform load testing

---

#### 6. Execute Ajan 4 - Database Manager
```bash
POST /api/agents/ajan4/execute
Content-Type: application/json

{
  "action": "get_tables",
  "db_path": "/tmp/test.db"
}
```

**Actions:**
- `execute_query` - Execute SQL query
- `get_tables` - List all tables
- `backup` - Create database backup
- `analyze` - Analyze database

---

#### 7. Execute Ajan 5 - Report Generator
```bash
POST /api/agents/ajan5/execute
Content-Type: application/json

{
  "action": "create_dashboard",
  "stats": [
    {"label": "Total Users", "value": "1,234"},
    {"label": "Active Sessions", "value": "567"}
  ]
}
```

**Actions:**
- `generate_html_report` - Generate HTML report
- `generate_markdown_report` - Generate Markdown report
- `create_dashboard` - Create dashboard HTML

---

## 🔒 Güvenlik (Opsiyonel)

API'nizi korumak için API Key ekleyin:

### 1. Vercel Environment Variables

```
API_KEY = your-secret-api-key-here
```

### 2. API'de Doğrulama

Request header'da:
```
Authorization: Bearer your-secret-api-key-here
```

---

## 🔧 Sorun Giderme

### Problem: Module not found

**Çözüm:** `requirements.txt` dosyasını kontrol edin:
```bash
Flask>=3.0.0
flask-cors>=4.0.0
requests>=2.31.0
beautifulsoup4>=4.12.0
```

### Problem: 500 Internal Server Error

**Çözüm:** Vercel logs'a bakın:
1. Vercel Dashboard → Project → Deployments
2. İlgili deployment'a tıklayın
3. "Runtime Logs" kontrol edin

### Problem: Cold Start Timeout

**Çözüm:** Vercel'in serverless fonksiyonları cold start yapabilir.
- İlk istek yavaş olabilir (~5-10 saniye)
- Sonraki istekler hızlıdır

---

## 📊 Monitoring

### Vercel Analytics

1. Vercel Dashboard → Project → Analytics
2. Request sayısı, response time görüntüleyin

### Custom Logging

Log dosyaları `/tmp` dizininde oluşturulur ancak serverless yapıda kalıcı değildir.

Production logging için:
- Vercel Runtime Logs kullanın
- External logging service ekleyin (Sentry, LogRocket)

---

## 🚀 Production Best Practices

### 1. Custom Domain

Vercel Dashboard → Project → Settings → Domains
- Kendi domain'inizi ekleyin
- `api.yourdomain.com` gibi

### 2. Environment Variables

Hassas bilgileri environment variables'da saklayın:
- API keys
- Database credentials
- Secret keys

### 3. Rate Limiting

API abuse'i önlemek için rate limiting ekleyin (app.py'da)

### 4. CORS Configuration

Production'da `CORS_ORIGINS` sadece güvenilir domain'lere izin verin:
```
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

### 5. Error Monitoring

Sentry gibi bir error tracking servisi ekleyin

---

## 📈 Scaling

Vercel otomatik scale eder:
- ✅ Zero config auto-scaling
- ✅ Global CDN
- ✅ Serverless functions
- ✅ 99.99% uptime

### Free Tier Limits:
- 100 GB bandwidth/month
- 100 serverless function invocations/day
- 6000 build minutes/month

### Pro Tier ($20/month):
- 1 TB bandwidth
- Unlimited invocations
- Advanced analytics

---

## 🎉 Deploy Tamamlandı!

Artık Ajan Sistemi API'niz canlıda ve dünya çapında erişilebilir!

**API URL:** `https://your-project.vercel.app`

**Test için:**
```bash
curl https://your-project.vercel.app/api/health
```

---

## 📚 Ek Kaynaklar

- [Vercel Python Docs](https://vercel.com/docs/functions/runtimes/python)
- [Flask Production Guide](https://flask.palletsprojects.com/en/3.0.x/deploying/)
- [Vercel Environment Variables](https://vercel.com/docs/projects/environment-variables)

---

## 💡 Sonraki Adımlar

1. ✅ Custom domain ekle
2. ✅ API documentation oluştur (Swagger/OpenAPI)
3. ✅ Authentication ekle
4. ✅ Rate limiting ekle
5. ✅ Monitoring/alerting kur
6. ✅ Frontend dashboard oluştur

**İyi çalışmalar!** 🚀
