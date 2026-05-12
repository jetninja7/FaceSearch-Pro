# Quick Reference Guide

## 🚀 Local Development Quickstart

### 1. Initial Setup (First Time)
```bash
# Clone repository
git clone https://github.com/your-org/facesearch-pro.git
cd facesearch-pro

# One-command setup
chmod +x setup.sh
./setup.sh

# Or manual setup:
cp .env.example .env.local
docker-compose build
docker-compose up -d
```

### 2. Access Services
```
Frontend:     http://localhost:3000
Backend API:  http://localhost:8000
API Swagger:  http://localhost:8000/docs
Grafana:      http://localhost:3001
Redis:        localhost:6379
PostgreSQL:   localhost:5432
Qdrant:       http://localhost:6333
```

### 3. Test Credentials
```
Email:    admin@example.com
Password: admin123
```

---

## 🛠️ Common Development Tasks

### View Logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f backend
docker-compose logs -f frontend

# Last 100 lines
docker-compose logs --tail=100 backend
```

### Access Database
```bash
# PostgreSQL CLI
docker-compose exec postgres psql -U postgres -d facesearch

# See all tables
\dt

# Exit psql
\q
```

### Database Queries
```bash
# Check users
SELECT id, email, created_at FROM "user";

# Check images
SELECT id, user_id, filename, status FROM image;

# Check API keys
SELECT id, user_id, name, is_active FROM api_key;
```

### Redis Commands
```bash
# Connect
docker-compose exec redis redis-cli

# Check all keys
KEYS *

# Get value
GET key_name

# Delete key
DEL key_name

# Flush all
FLUSHALL
```

### Backend Development
```bash
# SSH into backend
docker-compose exec backend bash

# Run migrations
alembic upgrade head

# Rollback
alembic downgrade -1

# Run tests
pytest tests/

# Format code
black app
flake8 app
```

### Frontend Development
```bash
# SSH into frontend
docker-compose exec frontend bash

# Install new package
npm install package-name

# Run tests
npm run test

# Build
npm run build
```

---

## 🔧 Environment Variables

Create `.env.local` (copy from `.env.example`):

```env
# Database
DATABASE_URL=postgresql://postgres:postgres@postgres:5432/facesearch

# Redis
REDIS_URL=redis://redis:6379/0

# JWT
JWT_SECRET_KEY=your-secret-key-change-this
JWT_ALGORITHM=HS256

# AWS
AWS_ACCESS_KEY_ID=your-key
AWS_SECRET_ACCESS_KEY=your-secret
AWS_S3_BUCKET=facesearch-images
AWS_REGION=us-east-1

# Stripe
STRIPE_SECRET_KEY=sk_test_...
STRIPE_PUBLIC_KEY=pk_test_...

# Qdrant
QDRANT_URL=http://qdrant:6333
QDRANT_API_KEY=

# Frontend
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
```

---

## 🧪 Testing

### Backend Tests
```bash
# All tests
cd backend
pytest tests/

# With coverage
pytest tests/ --cov=app --cov-report=html

# Specific test
pytest tests/test_auth.py::test_login_success

# Watch mode
pytest-watch tests/
```

### Frontend Tests
```bash
# Run tests
cd frontend
npm run test

# Watch mode
npm run test -- --watch

# Coverage
npm run test:coverage

# E2E tests
npm run test:e2e
```

---

## 📊 Monitoring & Debugging

### Health Checks
```bash
# API health
curl http://localhost:8000/health

# Services status
curl http://localhost:8000/health | jq '.services'
```

### View Metrics
```
Prometheus: http://localhost:9090
Grafana:    http://localhost:3001 (admin/admin)
```

### Debug API Requests
```bash
# Get JWT token
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@example.com","password":"admin123"}'

# Use token
curl -H "Authorization: Bearer YOUR_TOKEN" \
  http://localhost:8000/api/auth/me
```

---

## 🐳 Docker Compose Commands

```bash
# Start all services
docker-compose up -d

# Stop all services
docker-compose down

# Remove volumes (data loss!)
docker-compose down -v

# Rebuild images
docker-compose build

# View running services
docker-compose ps

# Execute command in container
docker-compose exec backend bash

# View logs
docker-compose logs -f

# Scale service
docker-compose up -d --scale backend=3
```

---

## 📁 Project Structure Quick View

```
facesearch-pro/
├── backend/              # FastAPI + Python
│   ├── app/
│   │   ├── api/         # Route handlers
│   │   ├── core/        # Config, security, DB
│   │   ├── models/      # Database models
│   │   ├── services/    # Business logic
│   │   └── tasks.py     # Celery async tasks
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/            # Next.js + React
│   ├── src/
│   │   ├── app/        # Pages & layouts
│   │   ├── api/        # API client
│   │   ├── store/      # State management
│   │   └── styles/     # CSS
│   ├── package.json
│   └── Dockerfile
├── infrastructure/      # K8s, monitoring
├── docs/               # Documentation
├── docker-compose.yml
└── README.md
```

---

## 🐛 Troubleshooting

### Container Won't Start
```bash
# Check logs
docker-compose logs backend

# Rebuild image
docker-compose build --no-cache backend

# Remove volume and restart
docker-compose down -v
docker-compose up -d
```

### Database Connection Error
```bash
# Check PostgreSQL is running
docker-compose ps postgres

# Check credentials in .env.local
# Wait for PostgreSQL to be ready (~10 seconds)
sleep 15
docker-compose restart backend
```

### Port Already in Use
```bash
# Check what's using port 3000
lsof -i :3000

# Kill process (macOS/Linux)
kill -9 <PID>

# Or change port in docker-compose.yml
```

### Out of Disk Space
```bash
# Remove unused Docker images
docker image prune

# Remove unused volumes
docker volume prune

# Clean up containers
docker container prune
```

---

## 💾 Database Backups

### Create Backup
```bash
docker-compose exec postgres pg_dump \
  -U postgres facesearch > backup.sql
```

### Restore Backup
```bash
# Drop existing database
docker-compose exec postgres psql -U postgres -c "DROP DATABASE facesearch;"

# Create new database
docker-compose exec postgres psql -U postgres -c "CREATE DATABASE facesearch;"

# Restore from backup
docker-compose exec -T postgres psql -U postgres facesearch < backup.sql
```

---

## 🔐 Security Quick Checks

- [ ] Change `JWT_SECRET_KEY` in `.env.local`
- [ ] Update `POSTGRES_PASSWORD` if using in production
- [ ] Enable CORS only for trusted domains
- [ ] Use HTTPS in production
- [ ] Rotate API keys regularly
- [ ] Enable two-factor authentication
- [ ] Review rate limiting thresholds
- [ ] Setup automatic backups

---

## 📚 Documentation References

- **Full Architecture**: See [ARCHITECTURE.md](ARCHITECTURE.md)
- **API Documentation**: See [docs/API.md](docs/API.md)
- **Deployment Guide**: See [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md)
- **Contributing**: See [docs/CONTRIBUTING.md](docs/CONTRIBUTING.md)
- **Setup Details**: See [SETUP_SUMMARY.md](SETUP_SUMMARY.md)

---

## 🎯 Common Workflows

### Adding a New API Endpoint

1. **Create schema** in `backend/app/schemas/schemas.py`
2. **Create route handler** in `backend/app/api/new_endpoint.py`
3. **Import in main.py**: `app.include_router(new_endpoint.router)`
4. **Test with curl** or Swagger UI
5. **Add test** in `backend/tests/`
6. **Update API docs** in `docs/API.md`

### Adding a New Frontend Page

1. **Create route** at `frontend/src/app/new-page/page.tsx`
2. **Add navigation** in header/sidebar
3. **Create components** if reusable
4. **Style with Tailwind**
5. **Test responsiveness**
6. **Add to navigation menu**

### Updating Database Schema

1. **Modify model** in `backend/app/models/models.py`
2. **Create migration**: `alembic revision --autogenerate -m "Description"`
3. **Review migration** in `backend/migrations/versions/`
4. **Apply migration**: `docker-compose exec backend alembic upgrade head`
5. **Update schemas** in `backend/app/schemas/schemas.py`

---

## ✅ Pre-Commit Checklist

- [ ] Code formatted (black, prettier)
- [ ] Tests passing (pytest, npm test)
- [ ] No console errors/warnings
- [ ] Environment variables documented
- [ ] Breaking changes noted in PR
- [ ] Documentation updated
- [ ] No hardcoded secrets
- [ ] Commit message is clear

---

## 🚀 Performance Tips

1. **Database**: Use indexes, avoid N+1 queries
2. **Caching**: Cache expensive operations in Redis
3. **Frontend**: Lazy load components, optimize images
4. **API**: Return only needed fields
5. **Async**: Use Celery for long-running tasks
6. **CDN**: Use CloudFront for static assets

---

## 📞 Getting Help

1. **Check existing docs** - Most questions answered
2. **Search GitHub issues** - Solution might exist
3. **Check logs** - Most errors explained there
4. **Ask in team chat** - Slack/Discord
5. **Create new issue** - Include logs and steps to reproduce

---

**Keep this guide handy while developing! 💚**
