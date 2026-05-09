# 💰 Finance Tracker Web

> একটি আধুনিক, সুন্দর এবং বাংলায় উপস্থাপিত ব্যক্তিগত অর্থ ব্যবস্থাপনা অ্যাপ্লিকেশন

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-blue.svg)
![Docker](https://img.shields.io/badge/Docker-Ready-blue.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## ✨ বৈশিষ্ট্য

- 📊 **ড্যাশবোর্ড** - সম্পদ, আয়, খরচ এবং সঞ্চয় হারের সারাংশ
- 💳 **অ্যাকাউন্ট** - একাধিক অ্যাকাউন্ট পরিচালনা (নগদ, ব্যাংক, মোবাইল ব্যাংকিং)
- 📝 **লেনদেন** - আয় ও খরচ ট্র্যাকিং
- 🏷️ **ক্যাটাগরি** - কাস্টম ক্যাটাগরি তৈরি
- 📈 **বাজেট** - মাসিক বাজেট সেট ও পর্যবেক্ষণ
- 🎯 **সেভিংস গোল** - আর্থিক লক্ষ্য সেট করুন
- 📊 **রিপোর্ট** - বিস্তারিত বিশ্লেষণ ও চার্ট
- ⚙️ **সেটিংস** - কাস্টমাইজেশন
- 🔐 **নিরাপত্তা** - রেট লিমিটিং, অডিট লগ

## 🛠️ টেকনোলজি স্ট্যাক

| Backend | Frontend | Database | DevOps |
|---------|----------|----------|--------|
| Python 3.11 | Tailwind CSS | PostgreSQL 15 | Docker |
| Flask 3.0 | Chart.js | SQLite (dev) | GitHub Actions |
| SQLAlchemy | Font Awesome | Redis Cache | Nginx |
| Flask-Login | Dark Mode | | Prometheus |

## 🚀 দ্রুত শুরু

### ১. ডকার দিয়ে চালান (প্রস্তাবিত)

```bash
# Clone করুন
git clone https://github.com/yourusername/finance-tracker-web.git
cd finance-tracker-web

# .env কপি করুন এবং সেট করুন
cp .env.example .env

# Docker Compose দিয়ে চালান
docker-compose up -d

# ব্রাউজারে খুলুন
http://localhost:5000
```

### ২. ম্যানুয়াল সেটআপ

```bash
# ক্লোন করুন
git clone https://github.com/yourusername/finance-tracker-web.git
cd finance-tracker-web

# ভার্চুয়াল এনভায়রনমেন্ট তৈরি
python -m venv venv
source venv/bin/activate  # Linux/Mac
.\venv\Scripts\activate   # Windows

# ডিপেন্ডেন্সি ইনস্টল
pip install -r requirements.txt

# ডাটাবেস ইনিশিয়ালাইজ
flask init-db

# সিড ডেটা (ঐচ্ছিক)
flask seed-data

# চালান
flask run
```

## 📁 প্রজেক্ট স্ট্রাকচার

```
finance_tracker_web/
├── app.py              # মূল অ্যাপ্লিকেশন
├── requirements.txt   # প্যাকেজ
├── routes/             # রুট হ্যান্ডলার
│   ├── auth.py        # অথেনটিকেশন
│   ├── main.py        # মূল রুট
│   ├── api.py         # REST API
│   └── admin.py       # অ্যাডমিন প্যানেল
├── templates/          # HTML টেমপ্লেট
│   ├── auth/
│   ├── main/
│   └── errors/
├── static/            # স্ট্যাটিক ফাইল
│   ├── css/
│   └── js/
├── .github/           # CI/CD
├── Dockerfile
├── docker-compose.yml
└── nginx.conf
```

## 🔧 CLI কমান্ড

```bash
# ডাটাবেস ইনিশিয়ালাইজ
flask init-db

# সিড ডেমো ডেটা
flask seed-data

# ব্যাকআপ তৈরি
flask create-backup
```

## 🔐 ডিফল্ট ক্রেডেনশিয়ালস

| পরিচয় | ব্যবহারকারী | পাসওয়ার্ড |
|--------|-------------|-----------|
| ডেমো ইউজার | demo | demo123 |
| অ্যাডমিন | admin | admin123 |

## 🐳 Docker সার্ভিস

| সার্ভিস | পোর্ট | বর্ণনা |
|---------|-------|--------|
| Web App | 5000 | Flask অ্যাপ্লিকেশন |
| PostgreSQL | 5432 | ডাটাবেস |
| Redis | 6379 | ক্যাশিং |
| Nginx | 80 | রিভার্স প্রক্সি |
| Adminer | 8080 | ডিবি অ্যাডমিন |
| Prometheus | 9090 | মেট্রিক্স |
| Grafana | 3000 | ড্যাশবোর্ড |

## 📊 API এন্ডপয়েন্টস

### ড্যাশবোর্ড
- `GET /api/dashboard/stats` - স্ট্যাটিসটিক্স

### অ্যাকাউন্ট
- `GET /api/accounts` - সব অ্যাকাউন্ট
- `POST /api/accounts` - নতুন অ্যাকাউন্ট
- `PUT /api/accounts/<id>` - আপডেট
- `DELETE /api/accounts/<id>` - ডিলিট

### লেনদেন
- `GET /api/transactions` - সব লেনদেন
- `POST /api/transactions` - নতুন লেনদেন
- `PUT /api/transactions/<id>` - আপডেট
- `DELETE /api/transactions/<id>` - ডিলিট

### ক্যাটাগরি
- `GET /api/categories` - সব ক্যাটাগরি
- `POST /api/categories` - নতুন ক্যাটাগরি
- `PUT /api/categories/<id>` - আপডেট
- `DELETE /api/categories/<id>` - ডিলিট

### বাজেট
- `GET /api/budgets` - সব বাজেট
- `POST /api/budgets` - নতুন বাজেট
- `PUT /api/budgets/<id>` - আপডেট
- `DELETE /api/budgets/<id>` - ডিলিট

## 🎨 UI ফিচারস

- 🌙 ডার্ক মোড (ডিফল্ট)
- ✨ গ্লাস মর্ফিজম ইফেক্ট
- 📱 মোবাইল রেসপন্সিভ
- 🎭 গ্র্যাডিয়েন্ট কার্ডস
- 📊 Chart.js ইন্টিগ্রেশন
- 🎨 বাংলা ইন্টারফেস

## 🔒 সিকিউরিটি ফিচারস

- Rate Limiting
- Password Hashing (bcrypt)
- CSRF Protection
- Audit Logging
- SQL Injection Prevention

## 📈 CI/CD পাইপলাইন

```
Push → Quality Check → Security Scan → Docker Build → Test → Deploy
                    ↓
              Deploy to Staging (develop branch)
                    ↓
              Deploy to Production (main branch)
                    ↓
              Backup Database
                    ↓
              Notify (Slack)
```

## 🧪 টেস্টিং

```bash
# ইউনিট টেস্ট রান
pytest tests/ -v

# কভারেজ দেখুন
pytest --cov=. --cov-report=html
```

## 📝 লাইসেন্স

MIT License - দেখুন [LICENSE](LICENSE) ফাইল

## 🤝 কন্ট্রিবিউশন

পুল রিকোয়েস্ট খুলুন। বড় পরিবর্তনের আগে ইস্যু খুলুন।

---

⭐ এই প্রজেক্ট যদি ভালো লাগে, স্টার দিতে ভুলবেন না!