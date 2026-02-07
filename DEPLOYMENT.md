# Deployment & Operations Guide

## Production Deployment

### System Requirements

#### Minimum
- **CPU**: 2 cores (Intel i5 or ARM equivalent)
- **RAM**: 4GB
- **Disk**: 10GB SSD
- **Network**: 25 Mbps upload/download

#### Recommended
- **CPU**: 4+ cores
- **RAM**: 8GB
- **Disk**: 50GB SSD
- **Network**: 100 Mbps+

### OS Support
- ✅ Linux (Ubuntu 20.04+, CentOS 8+)
- ✅ macOS (10.14+)
- ✅ Windows Server (2019+)
- ✅ Docker/Kubernetes

---

## Pre-Deployment Checklist

### Code Quality
- [ ] All endpoints tested with curl
- [ ] All React components load without errors
- [ ] No console errors or warnings
- [ ] 404s handled gracefully
- [ ] Errors logged appropriately

### Security
- [ ] OpenAI API key in environment variables (not in code)
- [ ] Database credentials secured
- [ ] CORS configured for your domain only
- [ ] Rate limiting enabled
- [ ] SQL injection tests passed
- [ ] XSS protection enabled

### Performance
- [ ] Frontend build optimized (`npm run build`)
- [ ] API response times < 3 seconds
- [ ] Database queries optimized
- [ ] No memory leaks in backend
- [ ] Load test passed (10+ concurrent users)

### Documentation
- [ ] README updated
- [ ] API endpoints documented
- [ ] Setup instructions clear
- [ ] Troubleshooting guide complete
- [ ] Change log updated

---

## Deployment Strategies

### Option 1: Traditional Server (Linux VPS)

#### Step 1: Prepare Server
```bash
# SSH into your server
ssh user@your-server.com

# Update system
sudo apt-get update && sudo apt-get upgrade -y

# Install dependencies
sudo apt-get install -y python3.10 python3.10-venv nodejs npm git
```

#### Step 2: Clone & Setup Backend
```bash
cd /opt
sudo git clone https://github.com/your-username/Deriv-Hackathon.git
cd Deriv-Hackathon/backend

# Create virtual environment
python3.10 -m venv venv
source venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt
pip install gunicorn

# Create .env file
nano .env
# Add: OPENAI_API_KEY=sk-your-key
```

#### Step 3: Setup Frontend
```bash
cd ../frontend

# Install and build
npm install
npm run build

# Assets now in: dist/
```

#### Step 4: Setup Nginx
```bash
sudo apt-get install -y nginx

# Create Nginx config
sudo nano /etc/nginx/sites-available/trading-analyst

# Add this config:
server {
    listen 80;
    server_name your-domain.com;

    # Frontend static files
    location / {
        root /opt/Deriv-Hackathon/frontend/dist;
        try_files $uri $uri/ /index.html;
    }

    # Backend API proxy
    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}

# Enable site
sudo ln -s /etc/nginx/sites-available/trading-analyst /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl reload nginx
```

#### Step 5: Setup Systemd Service (Auto-start)
```bash
sudo nano /etc/systemd/system/trading-analyst.service

# Add:
[Unit]
Description=AI Trading Analyst Backend
After=network.target

[Service]
Type=notify
User=www-data
WorkingDirectory=/opt/Deriv-Hackathon/backend
Environment="PATH=/opt/Deriv-Hackathon/backend/venv/bin"
ExecStart=/opt/Deriv-Hackathon/backend/venv/bin/gunicorn \
    -w 4 \
    -b 127.0.0.1:8000 \
    -k uvicorn.workers.UvicornWorker \
    app.main:app
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target

# Enable service
sudo systemctl daemon-reload
sudo systemctl enable trading-analyst
sudo systemctl start trading-analyst
sudo systemctl status trading-analyst
```

#### Step 6: Setup SSL (Let's Encrypt)
```bash
sudo apt-get install -y certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com

# Auto-renew
sudo systemctl enable certbot.timer
sudo systemctl start certbot.timer
```

#### Step 7: Monitor & Logs
```bash
# Check service status
sudo systemctl status trading-analyst

# View logs
sudo journalctl -u trading-analyst -f

# View Nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

---

### Option 2: Docker Deployment

#### Step 1: Create Backend Dockerfile
```dockerfile
# Deriv-Hackathon/backend/Dockerfile
FROM python:3.10-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt gunicorn

# Copy app
COPY . .

# Create data directories
RUN mkdir -p data/db data/chroma data/docs

# Run gunicorn
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "-k", "uvicorn.workers.UvicornWorker", "app.main:app"]
```

#### Step 2: Create Frontend Dockerfile
```dockerfile
# Deriv-Hackathon/frontend/Dockerfile
FROM node:18-alpine as build
WORKDIR /app
COPY package*.json .
RUN npm install
COPY . .
RUN npm run build

FROM nginx:alpine
COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
```

#### Step 3: Docker Compose
```yaml
version: '3.8'

services:
  backend:
    build: ./backend
    container_name: trading-analyst-backend
    ports:
      - "8000:8000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - DATABASE_URL=sqlite:///./data/db/trading_analyst.db
    volumes:
      - ./data:/app/data
    restart: always

  frontend:
    build: ./frontend
    container_name: trading-analyst-frontend
    ports:
      - "80:80"
    depends_on:
      - backend
    restart: always

volumes:
  data:
```

#### Step 4: Deploy
```bash
# Build and start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

---

### Option 3: Heroku Deployment

#### Step 1: Prepare Heroku
```bash
# Install Heroku CLI
# Visit: https://devcenter.heroku.com/articles/heroku-cli

heroku login
heroku create your-app-name
```

#### Step 2: Set Environment Variables
```bash
heroku config:set OPENAI_API_KEY=sk-your-key
heroku config:set DEBUG=false
```

#### Step 3: Add Procfile (root directory)
```
web: cd backend && gunicorn -w 4 -k uvicorn.workers.UvicornWorker --timeout 120 app.main:app
```

#### Step 4: Deploy
```bash
git push heroku main
```

#### Step 5: Verify
```bash
heroku logs --tail
heroku open
```

---

### Option 4: AWS Deployment (ECS)

#### Step 1: Create ECR Repository
```bash
aws ecr create-repository --repository-name trading-analyst
```

#### Step 2: Build & Push Image
```bash
docker build -t trading-analyst:latest ./backend
docker tag trading-analyst:latest <AWS_ACCOUNT_ID>.dkr.ecr.<REGION>.amazonaws.com/trading-analyst:latest
aws ecr get-login-password | docker login --username AWS --password-stdin <AWS_ACCOUNT_ID>.dkr.ecr.<REGION>.amazonaws.com
docker push <AWS_ACCOUNT_ID>.dkr.ecr.<REGION>.amazonaws.com/trading-analyst:latest
```

#### Step 3: Create ECS Task Definition (JSON)
```json
{
  "family": "trading-analyst",
  "networkMode": "awsvpc",
  "requiresCompatibilities": ["FARGATE"],
  "cpu": "256",
  "memory": "512",
  "containerDefinitions": [
    {
      "name": "trading-analyst",
      "image": "<AWS_ACCOUNT_ID>.dkr.ecr.<REGION>.amazonaws.com/trading-analyst:latest",
      "portMappings": [
        {
          "containerPort": 8000,
          "hostPort": 8000
        }
      ],
      "environment": [
        {
          "name": "OPENAI_API_KEY",
          "value": "sk-your-key"
        }
      ]
    }
  ]
}
```

#### Step 4: Deploy Service
```bash
# Create cluster
aws ecs create-cluster --cluster-name trading-analyst

# Register task definition
aws ecs register-task-definition --cli-input-json file://task-definition.json

# Create service
aws ecs create-service --cluster trading-analyst --service-name trading-analyst --task-definition trading-analyst --desired-count 1
```

---

## Monitoring & Maintenance

### Health Checks

#### Backend Health Monitor
```bash
# Create monitor.sh
#!/bin/bash
while true; do
    curl -s http://localhost:8000/health | jq .
    sleep 60
done
```

#### Automated Alerting
```python
import requests
import smtplib

def check_health():
    try:
        response = requests.get('http://localhost:8000/health', timeout=5)
        if response.status_code != 200:
            send_alert("Backend health check failed")
    except Exception as e:
        send_alert(f"Backend unreachable: {e}")

def send_alert(message):
    # Send email/Slack alert
    pass

# Run every 5 minutes via cron
# */5 * * * * python3 monitor.py
```

### Log Aggregation

#### Structured Logging
```python
# Add to backend/app/main.py
import logging
import json

class JSONFormatter(logging.Formatter):
    def format(self, record):
        log_obj = {
            'timestamp': self.formatTime(record),
            'level': record.levelname,
            'message': record.getMessage(),
            'module': record.module
        }
        return json.dumps(log_obj)

handler = logging.StreamHandler()
handler.setFormatter(JSONFormatter())
logging.getLogger().addHandler(handler)
```

#### Centralized Logging (ELK Stack)
```bash
# Install ELK on your server
# Then forward logs from applications
```

### Database Backups

#### SQLite Backup Script
```bash
#!/bin/bash
# backup.sh
BACKUP_DIR="/backups/trading-analyst"
DB_FILE="/opt/Deriv-Hackathon/data/db/trading_analyst.db"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR
cp $DB_FILE $BACKUP_DIR/trading_analyst_$TIMESTAMP.db
gzip $BACKUP_DIR/trading_analyst_$TIMESTAMP.db

# Keep last 30 days
find $BACKUP_DIR -name "*.db.gz" -mtime +30 -delete

echo "Backup completed: $BACKUP_DIR/trading_analyst_$TIMESTAMP.db.gz"
```

#### Schedule with Cron
```bash
# Run daily at 2 AM
0 2 * * * /opt/backup.sh
```

#### Restore from Backup
```bash
# Stop service
sudo systemctl stop trading-analyst

# Restore
gunzip -c /backups/trading-analyst_backup.db.gz > data/db/trading_analyst.db

# Restart
sudo systemctl start trading-analyst
```

### Database Migrations

#### Add Migration Support
```bash
# Install Alembic
pip install alembic

# Init migrations
alembic init alembic

# Create migration
alembic revision --autogenerate -m "Add new column"

# Apply migration
alembic upgrade head
```

---

## Performance Tuning

### Backend Optimization

#### Increase Worker Count
```bash
# For 4-core server, use 9 workers (4 * 2 + 1)
gunicorn -w 9 -k uvicorn.workers.UvicornWorker app.main:app
```

#### Enable Caching
```python
# Add to backend/app/main.py
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware

app.add_middleware(GZipMiddleware, minimum_size=1000)
```

#### Database Connection Pooling
```python
# In backend/app/database.py
engine = create_engine(
    DATABASE_URL,
    echo=False,
    pool_size=20,
    max_overflow=0,
    pool_recycle=3600
)
```

### Frontend Optimization

#### Production Build
```bash
cd frontend
npm run build
# Creates optimized dist/ folder
```

#### Enable Compression in Nginx
```nginx
gzip on;
gzip_types text/plain text/css application/json application/javascript;
gzip_min_length 1000;
```

#### Cache Static Assets
```nginx
location ~* \.(js|css|png|jpg)$ {
    expires 1y;
    add_header Cache-Control "public, immutable";
}
```

### RAG Performance

#### Batch Embeddings
```python
# In backend/app/rag.py
def batch_embed_documents(documents, batch_size=32):
    embeddings = []
    for i in range(0, len(documents), batch_size):
        batch = documents[i:i+batch_size]
        batch_embeddings = model.encode(batch)
        embeddings.extend(batch_embeddings)
    return embeddings
```

---

## Rollback Procedures

### Quick Rollback
```bash
# If deployment fails, restore previous version
docker-compose down
docker-compose up -d --build

# Or with git
git revert HEAD
git push
```

### Database Rollback
```bash
# Restore from backup
systemctl stop trading-analyst
cp /backups/trading_analyst_backup.db data/db/trading_analyst.db
systemctl start trading-analyst
```

---

## Scaling Guide

### Horizontal Scaling

#### Load Balancing with Nginx
```nginx
upstream backend {
    server 192.168.1.10:8000;
    server 192.168.1.11:8000;
    server 192.168.1.12:8000;
}

server {
    location /api {
        proxy_pass http://backend;
    }
}
```

#### Database Scaling
```bash
# Migrate to PostgreSQL for multi-instance support
DATABASE_URL=postgresql://user:password@db-host:5432/trading_analyst
```

### Vertical Scaling
- Increase server RAM → 16GB, 32GB
- Add more CPU cores → 8, 16, 32
- Upgrade to SSD with higher IOPS

---

## Common Issues & Fixes

| Issue | Cause | Solution |
|-------|-------|----------|
| 502 Bad Gateway | Backend crash | Check logs: `systemctl status trading-analyst` |
| Slow responses | High load | Scale horizontally or increase workers |
| Out of memory | Memory leak | Restart service, check for bulk operations |
| Database locked | Concurrent writes | Migrate to PostgreSQL |
| RAG slow | Large documents | Chunk documents, increase batch size |

---

## Maintenance Schedule

### Daily
- [ ] Monitor uptime & response times
- [ ] Check error logs
- [ ] Verify database integrity

### Weekly
- [ ] Database backups
- [ ] Log rotation
- [ ] Security updates check

### Monthly
- [ ] Full load test
- [ ] Performance review
- [ ] Documentation update
- [ ] User feedback review

### Quarterly
- [ ] Security audit
- [ ] Dependency updates
- [ ] Cost optimization review
- [ ] Disaster recovery test

---

## Support & Troubleshooting

### Emergency Contact Tree
1. Check logs: `journalctl -u trading-analyst -f`
2. Restart service: `systemctl restart trading-analyst`
3. Check disk space: `df -h`
4. Review recent changes: `git log --oneline -5`

### Getting Help
- Check QUICKSTART.md for setup issues
- See TESTING.md for integration issues
- Review PROJECT_SETUP.md for architecture
- Check logs for specific errors

---

## SLA Commitments

- **Uptime**: 99.5% (4 hours downtime/month)
- **Response Time**: 500ms - 3s (median)
- **Recovery Time**: 30 minutes for critical issues
- **Backup Retention**: 30 days

---

**Last Updated**: 2024  
**Status**: Production Ready  
**Version**: 2.0
