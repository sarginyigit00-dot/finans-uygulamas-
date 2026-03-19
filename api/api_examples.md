# 📡 API Examples - Ajan Sistemi

Bu dosya tüm API endpoint'lerini detaylı örneklerle açıklar.

---

## 🌐 Base URL

**Local:** `http://localhost:5000`
**Production:** `https://your-project.vercel.app`

---

## 📌 1. Health Check

### Request
```bash
GET /api/health
```

### cURL Example
```bash
curl http://localhost:5000/api/health
```

### Response
```json
{
  "status": "healthy",
  "timestamp": "2026-03-18T14:30:00.000Z",
  "agents_available": 5
}
```

---

## 📌 2. List All Agents

### Request
```bash
GET /api/agents
```

### cURL Example
```bash
curl http://localhost:5000/api/agents
```

### Response
```json
{
  "agents": {
    "ajan1": {
      "name": "Web Scraper & Data Collection",
      "description": "Web scraping, API calls, data extraction",
      "icon": "🕷️",
      "endpoint": "/api/agents/ajan1/execute"
    },
    "ajan2": { ... },
    "ajan3": { ... },
    "ajan4": { ... },
    "ajan5": { ... }
  },
  "total": 5,
  "timestamp": "2026-03-18T14:30:00.000Z"
}
```

---

## 🕷️ 3. Ajan 1 - Web Scraper

### 3.1 Fetch JSON from API

```bash
POST /api/agents/ajan1/execute
Content-Type: application/json

{
  "action": "fetch_json",
  "url": "https://jsonplaceholder.typicode.com/posts/1"
}
```

#### cURL Example
```bash
curl -X POST http://localhost:5000/api/agents/ajan1/execute \
  -H "Content-Type: application/json" \
  -d '{
    "action": "fetch_json",
    "url": "https://jsonplaceholder.typicode.com/posts/1"
  }'
```

#### Response
```json
{
  "success": true,
  "agent": "ajan1",
  "action": "fetch_json",
  "data": {
    "userId": 1,
    "id": 1,
    "title": "sunt aut facere...",
    "body": "quia et suscipit..."
  },
  "timestamp": "2026-03-18T14:30:00.000Z"
}
```

---

### 3.2 Extract Links from Webpage

```bash
POST /api/agents/ajan1/execute
Content-Type: application/json

{
  "action": "extract_links",
  "url": "https://example.com"
}
```

#### cURL Example
```bash
curl -X POST http://localhost:5000/api/agents/ajan1/execute \
  -H "Content-Type: application/json" \
  -d '{
    "action": "extract_links",
    "url": "https://example.com"
  }'
```

#### Response
```json
{
  "success": true,
  "agent": "ajan1",
  "action": "extract_links",
  "links": [
    {
      "text": "More information...",
      "url": "https://www.iana.org/domains/example"
    }
  ],
  "total": 1,
  "timestamp": "2026-03-18T14:30:00.000Z"
}
```

---

### 3.3 Extract Text from Webpage

```bash
POST /api/agents/ajan1/execute
Content-Type: application/json

{
  "action": "extract_text",
  "url": "https://example.com",
  "selector": "p"
}
```

#### cURL Example
```bash
curl -X POST http://localhost:5000/api/agents/ajan1/execute \
  -H "Content-Type: application/json" \
  -d '{
    "action": "extract_text",
    "url": "https://example.com",
    "selector": "p"
  }'
```

---

## 📁 4. Ajan 2 - File Processor

### 4.1 Scan Directory

```bash
POST /api/agents/ajan2/execute
Content-Type: application/json

{
  "action": "scan_directory",
  "path": ".",
  "extension": ".py"
}
```

#### cURL Example
```bash
curl -X POST http://localhost:5000/api/agents/ajan2/execute \
  -H "Content-Type: application/json" \
  -d '{
    "action": "scan_directory",
    "path": ".",
    "extension": ".py"
  }'
```

#### Response
```json
{
  "success": true,
  "agent": "ajan2",
  "action": "scan_directory",
  "files": [
    "ajan1_web_scraper.py",
    "ajan2_file_processor.py",
    "..."
  ],
  "total": 10,
  "timestamp": "2026-03-18T14:30:00.000Z"
}
```

---

### 4.2 Analyze Text File

```bash
POST /api/agents/ajan2/execute
Content-Type: application/json

{
  "action": "analyze_text",
  "filepath": "./README.md"
}
```

#### Response
```json
{
  "success": true,
  "agent": "ajan2",
  "action": "analyze_text",
  "analysis": {
    "file": "README.md",
    "total_chars": 15420,
    "total_lines": 342,
    "total_words": 2156,
    "unique_words": 845,
    "avg_word_length": 5.23,
    "most_common_words": {
      "the": 156,
      "ajan": 89,
      "to": 67
    }
  },
  "timestamp": "2026-03-18T14:30:00.000Z"
}
```

---

### 4.3 Convert CSV to JSON

```bash
POST /api/agents/ajan2/execute
Content-Type: application/json

{
  "action": "convert_csv_to_json",
  "csv_file": "./data.csv"
}
```

---

## 🔌 5. Ajan 3 - API Tester

### 5.1 Test Single Endpoint

```bash
POST /api/agents/ajan3/execute
Content-Type: application/json

{
  "action": "test_endpoint",
  "base_url": "https://jsonplaceholder.typicode.com",
  "method": "GET",
  "endpoint": "/posts/1",
  "expected_status": 200
}
```

#### cURL Example
```bash
curl -X POST http://localhost:5000/api/agents/ajan3/execute \
  -H "Content-Type: application/json" \
  -d '{
    "action": "test_endpoint",
    "base_url": "https://jsonplaceholder.typicode.com",
    "method": "GET",
    "endpoint": "/posts/1",
    "expected_status": 200
  }'
```

#### Response
```json
{
  "success": true,
  "agent": "ajan3",
  "action": "test_endpoint",
  "result": {
    "method": "GET",
    "url": "https://jsonplaceholder.typicode.com/posts/1",
    "status_code": 200,
    "elapsed_time": 0.234,
    "response_size": 292,
    "success": true,
    "expected_status": 200
  },
  "timestamp": "2026-03-18T14:30:00.000Z"
}
```

---

### 5.2 Load Test

```bash
POST /api/agents/ajan3/execute
Content-Type: application/json

{
  "action": "load_test",
  "base_url": "https://jsonplaceholder.typicode.com",
  "method": "GET",
  "endpoint": "/posts/1",
  "num_requests": 50,
  "concurrent": 10
}
```

#### Response
```json
{
  "success": true,
  "agent": "ajan3",
  "action": "load_test",
  "stats": {
    "total_requests": 50,
    "successful_requests": 50,
    "failed_requests": 0,
    "total_time": 5.23,
    "requests_per_second": 9.56,
    "avg_response_time": 0.523,
    "min_response_time": 0.234,
    "max_response_time": 1.234,
    "median_response_time": 0.456
  },
  "timestamp": "2026-03-18T14:30:00.000Z"
}
```

---

## 🗄️ 6. Ajan 4 - Database Manager

### 6.1 Execute Query

```bash
POST /api/agents/ajan4/execute
Content-Type: application/json

{
  "action": "execute_query",
  "db_path": "/tmp/mydb.db",
  "query": "SELECT * FROM users LIMIT 5"
}
```

#### cURL Example
```bash
curl -X POST http://localhost:5000/api/agents/ajan4/execute \
  -H "Content-Type: application/json" \
  -d '{
    "action": "execute_query",
    "db_path": "/tmp/mydb.db",
    "query": "SELECT sqlite_version()"
  }'
```

---

### 6.2 Get Tables

```bash
POST /api/agents/ajan4/execute
Content-Type: application/json

{
  "action": "get_tables",
  "db_path": "/tmp/mydb.db"
}
```

#### Response
```json
{
  "success": true,
  "agent": "ajan4",
  "action": "get_tables",
  "tables": ["users", "products", "orders"],
  "timestamp": "2026-03-18T14:30:00.000Z"
}
```

---

### 6.3 Backup Database

```bash
POST /api/agents/ajan4/execute
Content-Type: application/json

{
  "action": "backup",
  "db_path": "/tmp/mydb.db"
}
```

#### Response
```json
{
  "success": true,
  "agent": "ajan4",
  "action": "backup",
  "backup_file": "/tmp/backups/mydb_backup_20260318_143000.db",
  "timestamp": "2026-03-18T14:30:00.000Z"
}
```

---

### 6.4 Analyze Database

```bash
POST /api/agents/ajan4/execute
Content-Type: application/json

{
  "action": "analyze",
  "db_path": "/tmp/mydb.db"
}
```

#### Response
```json
{
  "success": true,
  "agent": "ajan4",
  "action": "analyze",
  "analysis": {
    "database": "/tmp/mydb.db",
    "type": "sqlite",
    "size_mb": 2.45,
    "total_tables": 3,
    "total_rows": 15420,
    "tables": [
      {
        "name": "users",
        "row_count": 1234,
        "columns": 5
      }
    ]
  },
  "timestamp": "2026-03-18T14:30:00.000Z"
}
```

---

## 📊 7. Ajan 5 - Report Generator

### 7.1 Generate HTML Report

```bash
POST /api/agents/ajan5/execute
Content-Type: application/json

{
  "action": "generate_html_report",
  "title": "Monthly Report",
  "data": {
    "summary": "Test results",
    "total": 100
  },
  "sections": [
    {
      "title": "Overview",
      "stats": [
        {"label": "Total Tests", "value": "100"},
        {"label": "Passed", "value": "95"}
      ]
    }
  ]
}
```

#### cURL Example
```bash
curl -X POST http://localhost:5000/api/agents/ajan5/execute \
  -H "Content-Type: application/json" \
  -d '{
    "action": "generate_html_report",
    "title": "Test Report",
    "data": {"status": "completed"},
    "sections": [{"title": "Summary", "content": "All tests passed"}]
  }'
```

---

### 7.2 Generate Markdown Report

```bash
POST /api/agents/ajan5/execute
Content-Type: application/json

{
  "action": "generate_markdown_report",
  "title": "Documentation",
  "data": {"version": "1.0.0"},
  "sections": [
    {
      "title": "Introduction",
      "content": "This is the documentation..."
    }
  ]
}
```

---

### 7.3 Create Dashboard

```bash
POST /api/agents/ajan5/execute
Content-Type: application/json

{
  "action": "create_dashboard",
  "stats": [
    {"label": "Total Users", "value": "1,234"},
    {"label": "Active Sessions", "value": "567"},
    {"label": "API Calls Today", "value": "8,901"},
    {"label": "Success Rate", "value": "98.5%"}
  ]
}
```

#### Response
```json
{
  "success": true,
  "agent": "ajan5",
  "action": "create_dashboard",
  "dashboard_file": "reports/dashboard_20260318_143000.html",
  "timestamp": "2026-03-18T14:30:00.000Z"
}
```

---

## 🔐 Authentication (Optional)

Eğer API_KEY eklediyseniz, tüm isteklere header ekleyin:

```bash
Authorization: Bearer your-api-key-here
```

### Example with Auth
```bash
curl -X POST http://localhost:5000/api/agents/ajan1/execute \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your-api-key-here" \
  -d '{"action": "fetch_json", "url": "https://api.example.com/data"}'
```

---

## 🧪 Testing Tips

### 1. Local Testing
```bash
# Start Flask server
cd ajanlar
python api/app.py

# In another terminal
python api/test_api.py
```

### 2. Production Testing
```bash
python api/test_api.py https://your-project.vercel.app
```

### 3. Postman Collection

Import bu endpoint'leri Postman'e:
1. File → Import → Raw Text
2. Bu dosyadaki request'leri kopyalayın
3. Environment variable olarak `BASE_URL` ekleyin

---

## 📊 Response Codes

| Code | Meaning | Description |
|------|---------|-------------|
| 200 | Success | Request başarılı |
| 400 | Bad Request | Geçersiz parametreler |
| 404 | Not Found | Endpoint bulunamadı |
| 500 | Server Error | Sunucu hatası |

---

## 💡 Best Practices

1. **Error Handling**: Her zaman response status'ü kontrol edin
2. **Timeouts**: Uzun işlemler için timeout ayarlayın
3. **Rate Limiting**: Çok fazla istek göndermekten kaçının
4. **Logging**: Önemli işlemleri loglayın
5. **Validation**: Input'ları validate edin

---

## 🎯 Use Cases

### Use Case 1: Web Monitoring
```
1. Ajan 1 ile web sitesini scrape et
2. Ajan 2 ile veriyi analiz et
3. Ajan 5 ile rapor oluştur
```

### Use Case 2: API Health Check
```
1. Ajan 3 ile API'leri test et
2. Ajan 4 ile sonuçları DB'ye kaydet
3. Ajan 5 ile dashboard oluştur
```

### Use Case 3: Data Pipeline
```
1. Ajan 1 ile external API'den veri çek
2. Ajan 2 ile veriyi transform et
3. Ajan 4 ile DB'ye kaydet
4. Ajan 5 ile rapor oluştur
```

---

**API dokümantasyonu tamamlandı!** 🚀

Sorularınız için: VERCEL_DEPLOYMENT.md dosyasına bakın.
