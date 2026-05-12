# FaceSearch Pro - Architecture Documentation

## System Overview

FaceSearch Pro is a production-ready AI-powered facial recognition and similarity search platform with the following architecture:

```
┌─────────────────────────────────────────────────────────────┐
│                     Client Layer                             │
│  (Next.js 15 + TypeScript + Tailwind + shadcn/ui)           │
│  - SPA with SSR support                                      │
│  - Real-time updates via WebSocket                           │
│  - Mobile responsive design                                  │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                  API Gateway Layer                           │
│  - Rate limiting                                            │
│  - Request validation                                       │
│  - JWT authentication                                       │
│  - API key management                                       │
└─────────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────────┐
│               FastAPI Backend Services                       │
│  - User management & auth                                    │
│  - Image indexing & search                                   │
│  - Face detection & embedding generation                    │
│  - Admin operations                                          │
│  - Webhook management                                        │
│  - Analytics & usage tracking                                │
└─────────────────────────────────────────────────────────────┘
                   ↙            ↓            ↘
        ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
        │ PostgreSQL   │  │ Qdrant       │  │ Redis        │
        │ (Metadata)   │  │ (Vectors)    │  │ (Cache/Queue)│
        └──────────────┘  └──────────────┘  └──────────────┘
                   ↓            ↓            ↓
        ┌──────────────┐  ┌──────────────┐  ┌──────────────┐
        │ AWS S3       │  │ Celery       │  │ Stripe       │
        │ (Images)     │  │ (Tasks)      │  │ (Billing)    │
        └──────────────┘  └──────────────┘  └──────────────┘
                            ↓
        ┌──────────────────────────────────────┐
        │    ML Pipeline                       │
        │ - Face Detection (RetinaFace)       │
        │ - Embedding Generation (ArcFace)    │
        │ - Similarity Scoring                │
        │ - Clustering & Deduplication        │
        └──────────────────────────────────────┘
```

## Technology Stack

### Frontend
- **Next.js 15** - React framework with App Router
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **shadcn/ui** - UI components
- **Zustand** - State management
- **React Query** - Data fetching
- **WebSocket** - Real-time updates
- **Zod** - Schema validation

### Backend
- **FastAPI** - Python async framework
- **PostgreSQL** - Primary database
- **Qdrant** - Vector similarity search
- **Redis** - Caching and queue broker
- **Celery** - Async task processing
- **Pydantic** - Data validation
- **SQLAlchemy** - ORM

### AI/ML
- **RetinaFace** - Face detection
- **InsightFace/ArcFace** - Face embeddings (512-dim)
- **CUDA/GPU** - Acceleration
- **OpenCV** - Image processing

### Infrastructure
- **Docker** - Containerization
- **Kubernetes** - Orchestration
- **Vercel** - Frontend hosting
- **AWS ECR/ECS** - Backend hosting
- **GitHub Actions** - CI/CD
- **Prometheus** - Metrics
- **Grafana** - Monitoring
- **ELK Stack** - Logging

### Security & Auth
- **JWT** - API authentication
- **OAuth 2.0** - Social login
- **bcrypt** - Password hashing
- **CORS** - Cross-origin protection
- **Rate limiting** - DDoS protection

### Payments
- **Stripe** - Subscription management
- **Webhook signing** - Secure callbacks

## Database Schema

### Core Tables
- `users` - User accounts
- `api_keys` - Developer API keys
- `images` - Uploaded images metadata
- `faces` - Detected faces
- `embeddings` - Face embeddings (stored in Qdrant)
- `search_history` - User searches
- `subscriptions` - Billing information
- `webhooks` - User webhooks
- `audit_logs` - System audit trail

### Vector Database (Qdrant)
- Collections per user/index
- Metadata: face_id, image_id, user_id, confidence
- Similarity search threshold configurable

## API Architecture

### Authentication Flow
1. User logs in (OAuth or email/password)
2. JWT token issued with expiry (1 hour)
3. Refresh token stored (7 days)
4. API key generated for developer usage

### Request Flow
1. Client sends request with JWT or API key
2. API Gateway validates and enriches request
3. FastAPI routes to appropriate handler
4. Rate limit checked
5. Handler processes request
6. Response returned with CORS headers

### Async Pipeline
1. Upload triggers async face detection job
2. Celery worker processes face detection
3. Embeddings generated and cached
4. Stored in Qdrant for similarity search
5. Webhook fired on completion

## Scalability Considerations

### Horizontal Scaling
- Stateless API services (load balanced)
- Multi-worker Celery configuration
- Qdrant cluster deployment
- PostgreSQL read replicas
- Redis cluster for caching

### Vertical Scaling
- GPU instances for ML inference
- Memory optimization for vector operations
- Connection pooling (pgbouncer)
- Caching strategies (2-tier: Redis + In-memory)

### Optimization
- Batch processing for embeddings
- Vector quantization for storage
- Image caching strategies
- Database query optimization
- CDN for image delivery

## Security Layers

1. **Transport** - HTTPS/TLS everywhere
2. **Authentication** - JWT + API keys
3. **Authorization** - RBAC with roles
4. **Input Validation** - Zod + Pydantic
5. **Rate Limiting** - Per user, per IP
6. **Encryption** - Data at rest (KMS), in transit (TLS)
7. **Audit Logging** - All actions logged
8. **CSRF Protection** - Token-based
9. **Bot Protection** - Captcha for signup

## Monitoring & Observability

### Metrics
- API response times
- ML inference latency
- Vector search performance
- Error rates
- Queue depth
- Database connection usage

### Logging
- Structured JSON logs
- Log levels: DEBUG, INFO, WARN, ERROR
- Centralized via ELK stack
- 30-day retention

### Tracing
- Request correlation IDs
- End-to-end latency tracking
- Service dependencies

## Development Workflow

1. Local development with Docker Compose
2. Feature branches with PR reviews
3. Automated testing (unit + integration + E2E)
4. Staging environment mirroring production
5. Blue-green deployments
6. Canary releases for backend changes

## Cost Optimization

- GPU instance spot pricing
- Reserved capacity for base load
- Image compression before storage
- Vector quantization
- Caching to reduce API calls
- Batch processing
- Auto-scaling policies

## Compliance & Privacy

- GDPR delete requests (right to be forgotten)
- Data retention policies
- Privacy policy and ToS
- Image encryption
- Access logging
- Data residency options
- COPPA compliance for users under 13

## Performance Targets

- API response time: < 200ms (p95)
- Face detection: < 5s per image
- Similarity search: < 500ms for 1M embeddings
- Image upload: < 30s (includes detection + embedding)
- Dashboard load: < 2s
- Mobile app compatibility

## Deployment Environments

- **Development** - Local with Docker Compose
- **Staging** - Pre-production mirror
- **Production** - Highly available setup
  - Frontend: Vercel CDN
  - API: Kubernetes cluster (AWS EKS)
  - Database: RDS Multi-AZ
  - Cache: ElastiCache Redis cluster
  - Vector DB: Qdrant cloud or self-hosted
  - Storage: S3 with CloudFront

## Disaster Recovery

- Automated backups (daily)
- RTO: 1 hour
- RPO: 15 minutes
- Cross-region replication
- Test recovery monthly
