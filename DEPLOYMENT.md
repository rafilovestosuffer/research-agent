# Finance Tracker Deployment Guide

## Quick Start

### Using Docker (Recommended)

```bash
# Build and run
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

### Manual Installation

```bash
# Clone repository
git clone https://github.com/rafilovestosuffer/research-agent.git
cd research-agent

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate    # Windows

# Install dependencies
pip install -r requirements.txt

# Set environment variables
cp .env.example .env

# Initialize database
flask db init
flask db migrate
flask db upgrade

# Run application
flask run
```

## Production Deployment

### System Requirements
- Python 3.11+
- PostgreSQL 15+
- Nginx
- Docker & Docker Compose
- 2GB RAM minimum

### Steps

1. **Configure Nginx**
   ```bash
   sudo cp nginx.conf /etc/nginx/sites-available/finance-tracker
   sudo ln -s /etc/nginx/sites-available/finance-tracker /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl reload nginx
   ```

2. **Setup PostgreSQL**
   ```bash
   sudo -u postgres psql
   CREATE DATABASE finance_tracker;
   CREATE USER ft_user WITH PASSWORD 'your_password';
   GRANT ALL PRIVILEGES ON DATABASE finance_tracker TO ft_user;
   ```

3. **Environment Variables**
   ```bash
   FLASK_APP=app.py
   FLASK_ENV=production
   DATABASE_URL=postgresql://ft_user:password@localhost/finance_tracker
   SECRET_KEY=your-secure-random-key
   ```

4. **Run with Gunicorn**
   ```bash
   gunicorn -w 4 -b 127.0.0.1:8000 app:app
   ```

## Monitoring

- Health check: `GET /health`
- Metrics: Configure Prometheus to scrape `/metrics`

## Troubleshooting

### Database connection issues
- Verify PostgreSQL is running
- Check DATABASE_URL environment variable
- Ensure database user has correct permissions

### Permission denied on uploads
- Check static/uploads directory permissions
- Ensure web server user can write to directory