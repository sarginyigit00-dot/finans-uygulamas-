# 🤖 Ajan Sistemi - Production API

5 özelleşmiş Python ajanını REST API olarak kullanın. Vercel'de deploy edilebilir, production-ready bir sistemdir.

---

## 🚀 Features

✅ **5 Specialized Agents**
- 🕷️ Web Scraper & Data Collection
- 📁 File Processor & Analysis
- 🔌 API Tester & Integration
- 🗄️ Database Manager
- 📊 Report Generator

✅ **Production Ready**
- Flask-based REST API
- Vercel deployment support
- CORS enabled
- Error handling
- Logging system

✅ **Easy to Use**
- Simple JSON API
- Comprehensive documentation
- Test scripts included
- cURL examples

---

## 📦 Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/yourusername/ajan-sistemi-api.git
cd ajan-sistemi-api
pip install -r requirements.txt
```

### 2. Run Locally

```bash
cd ajanlar
python api/app.py
```

API will be available at: `http://localhost:5000`

### 3. Test

```bash
# Health check
curl http://localhost:5000/api/health

# List agents
curl http://localhost:5000/api/agents

# Test Ajan 1
curl -X POST http://localhost:5000/api/agents/ajan1/execute \
  -H "Content-Type: application/json" \
  -d '{"action": "fetch_json", "url": "https://jsonplaceholder.typicode.com/posts/1"}'
```

---

## 🌐 Deploy to Vercel

### Step 1: Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/yourusername/ajan-sistemi-api.git
git push -u origin main
```

### Step 2: Deploy on Vercel

1. Go to [vercel.com](https://vercel.com)
2. Click **"Add New..." → "Project"**
3. Import your GitHub repository
4. Click **"Deploy"**

Done! Your API will be live at: `https://your-project.vercel.app`

📚 **Detailed Guide:** [VERCEL_DEPLOYMENT.md](VERCEL_DEPLOYMENT.md)

---

## 📡 API Endpoints

### Base Information

```
GET  /                    - API info
GET  /api/health          - Health check
GET  /api/agents          - List all agents
GET  /api/agents/{id}/status - Get agent status
POST /api/agents/{id}/execute - Execute agent
```

### Example: Execute Ajan 1

```bash
POST /api/agents/ajan1/execute
Content-Type: application/json

{
  "action": "fetch_json",
  "url": "https://api.example.com/data"
}
```

📚 **Full API Documentation:** [api/api_examples.md](api/api_examples.md)

---

## 🧪 Testing

### Automated Tests

```bash
# Test all endpoints
python api/test_api.py

# Test production
python api/test_api.py https://your-project.vercel.app
```

### Manual Testing

Use cURL, Postman, or Thunder Client with examples from [api_examples.md](api/api_examples.md)

---

## 🔧 Project Structure

```
ajanlar/
├── api/
│   ├── app.py              # Flask application
│   ├── __init__.py         # Vercel entry point
│   ├── wsgi.py             # WSGI handler
│   ├── test_api.py         # Test script
│   └── api_examples.md     # API documentation
├── ajan1_web_scraper.py    # Agent 1
├── ajan2_file_processor.py # Agent 2
├── ajan3_api_tester.py     # Agent 3
├── ajan4_database_manager.py # Agent 4
├── ajan5_report_generator.py # Agent 5
├── vercel.json             # Vercel config
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables
└── VERCEL_DEPLOYMENT.md    # Deployment guide
```

---

## ⚙️ Configuration

### Environment Variables

Create `.env` file (see `.env.example`):

```env
FLASK_ENV=production
DEBUG=False
PORT=5000
CORS_ORIGINS=*
```

For Vercel, add these in Dashboard → Settings → Environment Variables

---

## 🔐 Security (Optional)

Add API key authentication:

1. Set environment variable:
   ```
   API_KEY=your-secret-key
   ```

2. Send with requests:
   ```bash
   curl -H "Authorization: Bearer your-secret-key" \
        http://localhost:5000/api/agents
   ```

---

## 📊 Use Cases

### 1. Web Monitoring
```
Ajan 1 (scrape) → Ajan 2 (analyze) → Ajan 5 (report)
```

### 2. API Health Check
```
Ajan 3 (test APIs) → Ajan 4 (store results) → Ajan 5 (dashboard)
```

### 3. Data Pipeline
```
Ajan 1 (fetch data) → Ajan 2 (transform) → Ajan 4 (store) → Ajan 5 (visualize)
```

---

## 🛠️ Development

### Local Development

```bash
# Install dev dependencies
pip install -r requirements.txt

# Run with debug
FLASK_ENV=development DEBUG=True python api/app.py

# Run tests
python api/test_api.py
```

### Code Style

```bash
# Format code
black api/app.py

# Lint
flake8 api/
```

---

## 📈 Performance

- **Serverless:** Auto-scaling on Vercel
- **Global CDN:** Low latency worldwide
- **Cold Start:** ~2-5 seconds (first request)
- **Warm:** ~100-500ms response time

---

## 🐛 Troubleshooting

### Module not found

```bash
pip install -r requirements.txt
```

### Connection refused

Make sure Flask is running:
```bash
python api/app.py
```

### 500 Internal Server Error

Check logs:
- Local: Console output
- Vercel: Dashboard → Deployments → Runtime Logs

---

## 📚 Documentation

- [API Examples](api/api_examples.md) - All endpoints with examples
- [Vercel Deployment](VERCEL_DEPLOYMENT.md) - Deploy to production
- [Original README](README.md) - CLI agents documentation

---

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

---

## 📄 License

MIT License - feel free to use in your projects

---

## 🎯 Next Steps

- [ ] Deploy to Vercel
- [ ] Test all endpoints
- [ ] Add custom domain
- [ ] Set up monitoring
- [ ] Create frontend dashboard
- [ ] Add authentication

---

## 📞 Support

- **Documentation:** Check README files
- **Issues:** Open GitHub issue
- **Examples:** See [api_examples.md](api/api_examples.md)

---

**Built with ❤️ using Flask & Python**

🚀 **Deploy now:** [vercel.com](https://vercel.com)
