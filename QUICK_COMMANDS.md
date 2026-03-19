# ⚡ Quick Commands - Ajan Sistemi

Sık kullanılan komutlar için hızlı referans.

---

## 🚀 Local Development

### Start API Server
```bash
cd ajanlar
python api/app.py
```

### Test API Locally
```bash
# Health check
curl http://localhost:5000/api/health

# Test script
python api/test_api.py
```

---

## 📦 GitHub Commands

### First Time Setup
```bash
cd "c:\Users\PC\Documents\Yeni klasör\ajanlar"

git init
git add .
git commit -m "🎉 Initial commit: Ajan Sistemi API"
git remote add origin https://github.com/USERNAME/ajan-sistemi-api.git
git branch -M main
git push -u origin main
```

### Updates
```bash
git add .
git commit -m "Update: your message here"
git push
```

### Useful Git Commands
```bash
# Status
git status

# View changes
git diff

# View history
git log --oneline

# Undo changes (before commit)
git checkout -- .

# Create branch
git checkout -b feature/new-feature

# Switch branch
git checkout main
```

---

## 🌐 Vercel Deployment

### Via Web Interface
1. https://vercel.com
2. New Project
3. Import GitHub repo
4. Deploy

### Via CLI (Optional)
```bash
# Install Vercel CLI
npm i -g vercel

# Login
vercel login

# Deploy
cd ajanlar
vercel

# Deploy to production
vercel --prod
```

---

## 🧪 Testing Commands

### Test All Endpoints
```bash
# Local
python api/test_api.py

# Production
python api/test_api.py https://your-project.vercel.app
```

### Test Individual Agents

#### Ajan 1 - Web Scraper
```bash
curl -X POST http://localhost:5000/api/agents/ajan1/execute \
  -H "Content-Type: application/json" \
  -d '{"action":"fetch_json","url":"https://jsonplaceholder.typicode.com/posts/1"}'
```

#### Ajan 2 - File Processor
```bash
curl -X POST http://localhost:5000/api/agents/ajan2/execute \
  -H "Content-Type: application/json" \
  -d '{"action":"scan_directory","path":"."}'
```

#### Ajan 3 - API Tester
```bash
curl -X POST http://localhost:5000/api/agents/ajan3/execute \
  -H "Content-Type: application/json" \
  -d '{"action":"test_endpoint","base_url":"https://jsonplaceholder.typicode.com","method":"GET","endpoint":"/posts/1"}'
```

#### Ajan 4 - Database
```bash
curl -X POST http://localhost:5000/api/agents/ajan4/execute \
  -H "Content-Type: application/json" \
  -d '{"action":"get_tables","db_path":"/tmp/test.db"}'
```

#### Ajan 5 - Reports
```bash
curl -X POST http://localhost:5000/api/agents/ajan5/execute \
  -H "Content-Type: application/json" \
  -d '{"action":"create_dashboard","stats":[{"label":"Test","value":"100"}]}'
```

---

## 📝 Dependencies

### Install
```bash
pip install -r requirements.txt
```

### Update
```bash
pip install --upgrade -r requirements.txt
```

### Freeze
```bash
pip freeze > requirements.txt
```

---

## 🔧 Maintenance

### Check Logs
```bash
# Local logs
tail -f ajan1_log_*.txt
tail -f api_log_*.txt

# Vercel logs
# Go to Vercel Dashboard → Deployments → Runtime Logs
```

### Clean Up
```bash
# Remove log files
rm ajan*_log_*.txt
rm api_log_*.txt

# Remove databases
rm *.db

# Remove reports
rm -rf reports/ demo_reports/
```

### Reset Git
```bash
# Careful! This removes all untracked files
git clean -fd
```

---

## 🐍 Python Environment

### Create Virtual Environment
```bash
python -m venv venv
```

### Activate
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### Deactivate
```bash
deactivate
```

---

## 📊 Quick Tests

### One-Liner Tests
```bash
# Health
curl -s http://localhost:5000/api/health | python -m json.tool

# Agents list
curl -s http://localhost:5000/api/agents | python -m json.tool

# Quick Ajan 1 test
curl -s -X POST http://localhost:5000/api/agents/ajan1/execute \
  -H "Content-Type: application/json" \
  -d '{"action":"fetch_json","url":"https://jsonplaceholder.typicode.com/posts/1"}' \
  | python -m json.tool
```

---

## 🔍 Debugging

### Check Python Version
```bash
python --version
```

### Check Flask Installation
```bash
python -c "import flask; print(flask.__version__)"
```

### Check Dependencies
```bash
pip list
```

### Verify API is Running
```bash
# Windows
netstat -ano | findstr :5000

# Linux/Mac
lsof -i :5000
```

---

## 🌍 Environment Variables

### Set Locally (Windows)
```cmd
set FLASK_ENV=development
set DEBUG=True
python api/app.py
```

### Set Locally (Linux/Mac)
```bash
export FLASK_ENV=development
export DEBUG=True
python api/app.py
```

### Use .env File
```bash
# Create .env
cp .env.example .env

# Edit .env with your values
# Then run with python-dotenv
pip install python-dotenv
python api/app.py
```

---

## 📦 Docker (Optional)

### Build
```bash
docker build -t ajan-sistemi-api .
```

### Run
```bash
docker run -p 5000:5000 ajan-sistemi-api
```

### Stop
```bash
docker stop $(docker ps -q --filter ancestor=ajan-sistemi-api)
```

---

## 🎯 Cheat Sheet

| Task | Command |
|------|---------|
| Start API | `python api/app.py` |
| Test API | `python api/test_api.py` |
| Git push | `git add . && git commit -m "msg" && git push` |
| Install deps | `pip install -r requirements.txt` |
| Health check | `curl http://localhost:5000/api/health` |
| View logs | `tail -f api_log_*.txt` |

---

## 🚨 Emergency Commands

### Kill Process on Port 5000
```bash
# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:5000 | xargs kill -9
```

### Force Reset
```bash
git reset --hard HEAD
git clean -fd
```

### Rollback Last Commit
```bash
git reset HEAD~1
```

---

## 📚 Documentation Links

- Full Deployment: [DEPLOY_GUIDE.md](DEPLOY_GUIDE.md)
- API Examples: [api/api_examples.md](api/api_examples.md)
- Vercel Guide: [VERCEL_DEPLOYMENT.md](VERCEL_DEPLOYMENT.md)
- Quick Start: [QUICKSTART.md](QUICKSTART.md)

---

**Keep this file handy for quick reference!** 📌
