# FaceSearch Pro - AI-Powered Face Search Platform

A production-ready, scalable AI face search platform for finding similar faces in images. Built with modern tech stack including Next.js, FastAPI, PostgreSQL, and vector databases.

## Features

### Core Functionality
- 🔍 **Smart Face Detection** - Detect multiple faces in images using RetinaFace
- 🧠 **Face Embeddings** - Generate high-dimensional embeddings using ArcFace
- ⚡ **Similarity Search** - Find similar faces using vector similarity (cosine distance)
- 📊 **Confidence Scoring** - Show match confidence and ranking
- 🎯 **Batch Processing** - Index thousands of images efficiently
- 🔄 **Image Deduplication** - Automatic duplicate face detection

### Developer Platform
- 🔑 **API Keys** - Generate and manage developer API keys
- 📈 **Usage Analytics** - Track API usage and quotas
- 🪝 **Webhooks** - Real-time notifications on indexing completion
- 📚 **OpenAPI Docs** - Auto-generated API documentation
- 🔌 **SDKs** - Python, JavaScript/TypeScript, and cURL examples

### User Features
- 👤 **Authentication** - Email/password and OAuth (Google) login
- 💳 **Subscription Tiers** - Free, Professional, Enterprise plans
- 📊 **Dashboard** - Visual analytics and search history
- 🌙 **Dark/Light Mode** - Theme preferences
- 📱 **Mobile Responsive** - Works seamlessly on all devices
- 🔐 **GDPR Compliance** - Delete requests and privacy controls

### Admin Features
- 🛡️ **Moderation Dashboard** - Review and manage user content
- 📋 **Audit Logs** - Track all system activities
- ⚙️ **System Settings** - Configure quotas, thresholds, and policies
- 📊 **Analytics** - Business metrics and usage patterns
- 🔍 **User Management** - User administration and role assignment

### Security
- 🔐 **JWT Authentication** - Secure token-based auth
- 🛡️ **Rate Limiting** - DDoS protection
- 🔒 **Encryption** - Data at rest and in transit
- 🤖 **Bot Protection** - Captcha on signup
- 📝 **Audit Logging** - Complete activity trail
- 🔑 **RBAC** - Role-based access control

### Infrastructure
- 🐳 **Docker** - Full containerization
- ☸️ **Kubernetes** - Production orchestration
- 📊 **Prometheus & Grafana** - Monitoring and metrics
- 🔄 **CI/CD** - GitHub Actions automation
- 🚀 **Vercel & AWS** - Cloud deployment

## Tech Stack

### Frontend
- **Next.js 15** - React framework with App Router and SSR
- **TypeScript** - Type safety and better DX
- **Tailwind CSS** - Utility-first styling
- **shadcn/ui** - Accessible UI components
- **Zustand** - Lightweight state management
- **React Query** - Server state management
- **Zod** - Runtime schema validation

### Backend
- **FastAPI** - Modern Python async web framework
- **PostgreSQL** - Primary relational database
- **Qdrant** - Vector similarity search engine
- **Redis** - Caching and message broker
- **Celery** - Distributed task queue
- **SQLAlchemy** - ORM and database toolkit
- **Pydantic** - Data validation

### AI/ML
- **RetinaFace** - Face detection model
- **InsightFace** - Face recognition and embedding generation
- **ArcFace** - Face embedding training
- **OpenCV** - Image processing

### Infrastructure
- **Docker** - Containerization
- **Docker Compose** - Local development
- **Kubernetes** - Production orchestration
- **Vercel** - Frontend hosting
- **AWS ECR/ECS** - Container registry and orchestration
- **AWS S3** - Image storage
- **AWS RDS** - Managed database
- **Prometheus** - Metrics collection
- **Grafana** - Visualization
- **ELK Stack** - Centralized logging

## Quick Start

### Prerequisites
- Docker & Docker Compose
- Git
- Node.js 18+ (for local development)
- Python 3.11+ (for backend development)

### Option 1: Docker Compose (Recommended for local development)

```bash
# Clone the repository
git clone https://github.com/your-org/facesearch-pro.git
cd facesearch-pro

# Copy environment template
cp .env.example .env.local

# Start services
docker-compose up -d

# Initialize database
docker-compose exec backend python -m alembic upgrade head

# Create admin user
docker-compose exec backend python -m app.scripts.create_admin --email admin@example.com --password admin123

# Access services
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/docs
# Grafana: http://localhost:3001
```

### Option 2: Local Development

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python -m alembic upgrade head
python -m uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd frontend
npm install
npm run dev
# Open http://localhost:3000
```

## Project Structure

```
facesearch-pro/
├── frontend/                 # Next.js frontend application
│   ├── src/
│   │   ├── app/             # App Router pages
│   │   ├── components/      # React components
│   │   ├── lib/             # Utilities (API client, auth)
│   │   ├── hooks/           # Custom React hooks
│   │   ├── types/           # TypeScript types
│   │   ├── store/           # Zustand stores
│   │   └── styles/          # Global styles
│   ├── public/              # Static assets
│   └── package.json
│
├── backend/                  # FastAPI backend service
│   ├── app/
│   │   ├── api/             # API route handlers
│   │   ├── services/        # Business logic
│   │   ├── models/          # SQLAlchemy models
│   │   ├── schemas/         # Pydantic schemas
│   │   ├── core/            # Config, security, constants
│   │   ├── middleware/      # Custom middleware
│   │   ├── utils/           # Helper functions
│   │   ├── tasks.py         # Celery tasks
│   │   └── main.py          # Application entry
│   ├── migrations/          # Database migrations
│   ├── tests/               # Unit and integration tests
│   └── requirements.txt
│
├── ml-pipeline/             # ML model services
│   ├── face_detection.py    # RetinaFace wrapper
│   ├── embeddings.py        # ArcFace embedding generation
│   └── similarity.py        # Vector similarity scoring
│
├── infrastructure/          # Deployment configs
│   ├── kubernetes/          # K8s manifests
│   ├── docker/              # Custom dockerfiles
│   ├── terraform/           # IaC configuration
│   └── prometheus.yml       # Monitoring config
│
├── docs/                    # Documentation
│   ├── API.md              # API specification
│   ├── DEPLOYMENT.md       # Deployment guide
│   └── CONTRIBUTING.md     # Contribution guidelines
│
├── docker-compose.yml       # Local development setup
├── package.json            # Root package
└── README.md               # This file
```

## Database Schema

Key tables in PostgreSQL:

```sql
-- Users and authentication
users (id, email, password_hash, created_at, ...)
subscriptions (id, user_id, tier, status, ...)
api_keys (id, user_id, key_hash, name, created_at, ...)

-- Images and faces
images (id, user_id, url, size, uploaded_at, ...)
faces (id, image_id, x, y, width, height, confidence, ...)
embeddings (id, face_id, vector)  -- Actually stored in Qdrant

-- Search and history
search_queries (id, user_id, image_id, results_count, ...)
search_results (id, query_id, matched_face_id, similarity_score, ...)

-- Administration
audit_logs (id, user_id, action, resource, timestamp, ...)
webhooks (id, user_id, url, events, ...)
```

Vector storage in Qdrant:
- Collections: `{user_id}_embeddings`
- Points: Face embeddings (512-dimensional vectors)
- Metadata: face_id, image_id, user_id, confidence_score

## API Examples

### Login
```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "password123"}'
```

### Create API Key
```bash
curl -X POST http://localhost:8000/api/apikey/create \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"name": "My App"}'
```

### Index Images
```bash
curl -X POST http://localhost:8000/api/index \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -F "file=@image.jpg" \
  -F "index_name=my_index"
```

### Search for Similar Faces
```bash
curl -X POST http://localhost:8000/api/search \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -F "file=@query_image.jpg" \
  -F "index_name=my_index" \
  -F "limit=10"
```

See [API.md](./docs/API.md) for complete documentation.

## Configuration

### Backend (.env)
```env
DATABASE_URL=postgresql://user:pass@localhost/facesearch
REDIS_URL=redis://localhost:6379
QDRANT_URL=http://localhost:6333
JWT_SECRET_KEY=your-secret-key
AWS_S3_BUCKET=your-bucket
STRIPE_SECRET_KEY=sk_test_xxx
ENVIRONMENT=production
LOG_LEVEL=INFO
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_BASE_URL=https://api.facesearch.pro
NEXT_PUBLIC_STRIPE_PUBLIC_KEY=pk_test_xxx
NEXT_PUBLIC_GOOGLE_CLIENT_ID=xxx.apps.googleusercontent.com
```

## Deployment

### Production Deployment (AWS)

1. **Build and Push Images**
   ```bash
   docker build -f infrastructure/docker/Dockerfile.backend -t facesearch-backend:latest .
   docker tag facesearch-backend:latest 123456789.dkr.ecr.us-east-1.amazonaws.com/facesearch-backend:latest
   docker push 123456789.dkr.ecr.us-east-1.amazonaws.com/facesearch-backend:latest
   ```

2. **Deploy to Kubernetes**
   ```bash
   kubectl apply -f infrastructure/kubernetes/
   ```

3. **Frontend Deployment (Vercel)**
   ```bash
   vercel deploy --prod
   ```

See [DEPLOYMENT.md](./docs/DEPLOYMENT.md) for detailed instructions.

## Testing

```bash
# Run all tests
npm run test

# Run with coverage
npm run test:coverage

# E2E tests
npm run test:e2e

# Backend tests
cd backend
pytest
pytest --cov=app tests/

# Frontend tests
cd frontend
npm run test
npm run test:e2e
```

## Monitoring

### Prometheus Metrics
- API endpoint latency
- ML inference latency
- Queue depth
- Vector search performance
- Database connection pool

### Grafana Dashboards
- System health
- API performance
- ML pipeline metrics
- User analytics
- Error rates

Access Grafana at http://localhost:3001 (default: admin/admin)

## Development Guidelines

1. **Code Style** - Follow PEP 8 (Python) and ESLint config (JavaScript)
2. **Commits** - Use conventional commits (feat:, fix:, docs:, etc.)
3. **Branches** - Feature branches from `develop`
4. **PRs** - Require 2 approvals before merge
5. **Testing** - Maintain >80% code coverage

See [CONTRIBUTING.md](./docs/CONTRIBUTING.md) for details.

## Performance

### Optimization Tips
- Use image compression (JPEG ~80% quality)
- Batch embeddings for faster indexing
- Enable Redis caching
- Use PostgreSQL connection pooling
- Deploy with GPU acceleration

### Benchmarks
- Face detection: ~200-500ms per image (depends on image size)
- Embedding generation: ~50-100ms per face
- Vector search (1M embeddings): <500ms (p95)
- API response time: <200ms (p95)

## Security Considerations

1. **Encryption** - All passwords use bcrypt + salt
2. **Data at Rest** - S3 encryption, encrypted database
3. **In Transit** - HTTPS/TLS everywhere
4. **Authentication** - JWT with 1-hour expiry
5. **Rate Limiting** - 100 requests/minute per IP
6. **Input Validation** - All inputs validated with Zod/Pydantic
7. **CORS** - Whitelist allowed origins
8. **Logging** - Sensitive data stripped from logs

## GDPR & Privacy

- User consent for face indexing
- Delete request (right to be forgotten) support
- Data retention policies configurable
- No third-party tracking
- Privacy policy and Terms of Service included

## Cost Optimization

### Strategies
- Use spot instances for GPU workers
- S3 Intelligent-Tiering for images
- Qdrant quantization for vector storage
- Redis for caching to reduce DB load
- Auto-scaling based on queue depth
- Image compression before storage

### Estimated Monthly Costs (startup scale)
- AWS ECS: $200-500
- RDS PostgreSQL: $100-300
- ElastiCache Redis: $50-150
- S3 Storage: $10-100 (depends on usage)
- Qdrant Cloud: $50-200
- Stripe fees: 2.9% + $0.30 per transaction

## Support & Community

- 📧 Email: support@facesearch.pro
- 💬 Discord: [Join Community](https://discord.gg/facesearch)
- 📖 Docs: https://docs.facesearch.pro
- 🐛 Issues: [GitHub Issues](https://github.com/your-org/facesearch-pro/issues)

## License

MIT License - See LICENSE file for details

## Contributors

- Your Name (@github_handle)
- Additional contributors welcome!

## Roadmap

- [ ] Mobile app (React Native)
- [ ] Advanced clustering features
- [ ] Custom model fine-tuning
- [ ] Real-time video search
- [ ] Integration marketplace
- [ ] Multi-language support
- [ ] Enterprise SSO

---

**Built with ❤️ for the AI community**
