# Development Guide

## Table of Contents
1. [Local Development Setup](#local-development-setup)
2. [Project Structure](#project-structure)
3. [Development Workflow](#development-workflow)
4. [Code Standards](#code-standards)
5. [Common Tasks](#common-tasks)
6. [Debugging](#debugging)
7. [Performance Testing](#performance-testing)

---

## Local Development Setup

### Prerequisites
- Docker Desktop (includes Docker & Docker Compose)
- Git
- VS Code (optional but recommended)
- Python 3.11+ (for local Python development)
- Node.js 18+ (for local Node development)

### Initial Setup

**Option 1: Using Setup Script (Recommended)**
```bash
# Windows
setup.bat

# macOS/Linux
chmod +x setup.sh
./setup.sh
```

**Option 2: Manual Setup**
```bash
# Copy environment template
cp .env.example .env.local

# Build and start services
docker-compose build
docker-compose up -d

# Apply database migrations
docker-compose exec backend alembic upgrade head
```

### Verify Setup
```bash
# Check services
docker-compose ps

# Test API
curl http://localhost:8000/health

# Open frontend
open http://localhost:3000
```

---

## Project Structure

### Backend Structure
```
backend/
├── app/
│   ├── api/              # Route handlers
│   │   ├── __init__.py
│   │   ├── auth.py       # Auth endpoints
│   │   └── apikey.py     # API key endpoints
│   ├── core/             # Core functionality
│   │   ├── config.py     # Settings
│   │   ├── security.py   # JWT, passwords
│   │   ├── database.py   # DB connection
│   │   └── constants.py  # Constants
│   ├── models/           # Database models
│   │   └── models.py
│   ├── schemas/          # Request/response schemas
│   │   └── schemas.py
│   ├── services/         # Business logic
│   │   ├── user_service.py
│   │   └── api_key_service.py
│   ├── middleware/       # Custom middleware
│   ├── utils/            # Helpers
│   ├── tasks.py          # Celery tasks
│   └── main.py           # FastAPI app
├── migrations/           # Alembic migrations
├── tests/                # Unit tests
├── requirements.txt
└── Dockerfile
```

### Frontend Structure
```
frontend/
├── src/
│   ├── app/              # App Router pages
│   │   ├── page.tsx      # Landing page
│   │   ├── login/
│   │   ├── signup/
│   │   ├── dashboard/
│   │   ├── search/
│   │   ├── layout.tsx
│   │   └── providers.tsx
│   ├── components/       # React components
│   ├── hooks/            # Custom hooks
│   ├── lib/              # Utilities
│   ├── api/              # API client
│   ├── store/            # State management
│   ├── styles/           # CSS
│   ├── types/            # TypeScript types
│   └── utils/            # Helpers
├── public/               # Static assets
├── package.json
└── Dockerfile
```

---

## Development Workflow

### 1. Starting Development
```bash
# Start all services
docker-compose up -d

# Or start individual services
docker-compose up -d postgres redis
docker-compose up -d backend frontend

# Check status
docker-compose ps
```

### 2. Backend Development

**Edit Backend Code**
```bash
# Backend uses hot reload - just edit and save
# Changes automatically reflected in http://localhost:8000
```

**Access Backend Shell**
```bash
docker-compose exec backend bash

# Inside container:
cd /app
python -m pytest tests/
python -m black app
python -m flake8 app
```

**Database Changes**
```bash
# Make changes to models in app/models/models.py
# Then create migration
docker-compose exec backend alembic revision --autogenerate -m "Add new field"

# Review migration in migrations/versions/
# Apply it
docker-compose exec backend alembic upgrade head
```

### 3. Frontend Development

**Edit Frontend Code**
```bash
# Frontend uses hot reload - just edit and save
# Changes automatically reflected in http://localhost:3000
```

**Access Frontend Shell**
```bash
docker-compose exec frontend bash

# Inside container:
cd /app
npm run test
npm run lint
npm run format
```

### 4. API Testing

**Using curl**
```bash
# Get JWT token
TOKEN=$(curl -s -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@example.com","password":"admin123"}' | jq -r '.access_token')

# Use token
curl -H "Authorization: Bearer $TOKEN" \
  http://localhost:8000/api/auth/me
```

**Using Swagger UI**
```
http://localhost:8000/docs
```

**Using Postman**
- Import Postman collection from `/docs/postman/` (create this when needed)
- Set `{{base_url}}` to `http://localhost:8000`
- Set `{{token}}` to your JWT token

---

## Code Standards

### Python (Backend)

**Style Guide**
- Follow PEP 8
- Use type hints for all functions
- Max line length: 100 characters
- Use descriptive variable names

**Format Code**
```bash
# Inside backend container or local venv
black app              # Format
flake8 app             # Lint
pylint app             # Advanced linting
```

**Example Function**
```python
def get_user_by_email(email: str, db: Session) -> Optional[User]:
    """
    Retrieve a user by email address.
    
    Args:
        email: User email address
        db: Database session
    
    Returns:
        User object if found, None otherwise
    
    Raises:
        ValueError: If email is invalid
    """
    if not email or "@" not in email:
        raise ValueError("Invalid email format")
    
    return db.query(User).filter(User.email == email).first()
```

### TypeScript/JavaScript (Frontend)

**Style Guide**
- Use Prettier for formatting
- Use ESLint for linting
- Follow React best practices
- Use TypeScript for type safety

**Format Code**
```bash
# Inside frontend container or locally
npm run format          # Format with Prettier
npm run lint            # Lint with ESLint
npm run lint:fix        # Auto-fix issues
```

**Example Component**
```typescript
interface UserDashboardProps {
  userId: number;
  userName: string;
}

export function UserDashboard({ userId, userName }: UserDashboardProps) {
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        setLoading(true);
        const data = await apiClient.dashboard.getStats(userId);
        setStats(data);
      } catch (err) {
        setError(err instanceof Error ? err.message : "Unknown error");
      } finally {
        setLoading(false);
      }
    };

    fetchStats();
  }, [userId]);

  if (loading) return <Skeleton />;
  if (error) return <ErrorMessage message={error} />;
  
  return <Dashboard stats={stats} userName={userName} />;
}
```

---

## Common Tasks

### Adding a New API Endpoint

1. **Create schema** in `backend/app/schemas/schemas.py`
```python
class MyRequestSchema(BaseModel):
    field: str
    value: int
```

2. **Create route** in `backend/app/api/my_endpoint.py`
```python
from fastapi import APIRouter

router = APIRouter(prefix="/api/my-endpoint")

@router.post("/")
async def create_item(req: MyRequestSchema):
    return {"status": "success"}
```

3. **Import in** `backend/app/main.py`
```python
from app.api import my_endpoint
app.include_router(my_endpoint.router)
```

4. **Test in Swagger**
```
http://localhost:8000/docs
```

### Adding a New Frontend Page

1. **Create route** at `frontend/src/app/my-page/page.tsx`
```typescript
export default function MyPage() {
  return <div>My Page</div>;
}
```

2. **Add navigation** in header/sidebar

3. **Test**
```
http://localhost:3000/my-page
```

### Updating Database Schema

1. **Modify model** in `backend/app/models/models.py`
```python
class User(Base):
    __tablename__ = "user"
    id = Column(Integer, primary_key=True)
    new_field = Column(String)  # Add this
```

2. **Create migration**
```bash
docker-compose exec backend \
  alembic revision --autogenerate -m "Add new_field to user"
```

3. **Review** `backend/migrations/versions/xxx_add_new_field.py`

4. **Apply**
```bash
docker-compose exec backend alembic upgrade head
```

5. **Update schema** in `backend/app/schemas/schemas.py`

---

## Debugging

### Backend Debugging

**View Logs**
```bash
docker-compose logs -f backend
```

**Add Logging**
```python
import logging
logger = logging.getLogger(__name__)

logger.debug("Debug message")
logger.info("Info message")
logger.error("Error message")
```

**Use Python Debugger**
```python
import pdb; pdb.set_trace()  # Breakpoint
```

**Check Database**
```bash
docker-compose exec postgres psql -U postgres -d facesearch
SELECT * FROM "user";
\dt  # List tables
```

### Frontend Debugging

**Browser DevTools**
- Open http://localhost:3000
- Press F12 or right-click → Inspect
- Check Console, Network, Application tabs

**Add Logging**
```typescript
console.debug("Debug message");
console.log("Info message");
console.error("Error message");
```

**React DevTools**
- Install React DevTools extension
- Inspect component state and props
- Check performance

**VS Code Debugger**
- Add breakpoints in VS Code
- Run with Node debugger enabled

---

## Performance Testing

### Load Testing with Apache Bench
```bash
# Install (macOS)
brew install httpd

# Test endpoint
ab -n 1000 -c 10 http://localhost:8000/health

# Test with authentication
ab -H "Authorization: Bearer TOKEN" -n 1000 -c 10 http://localhost:8000/api/auth/me
```

### Database Performance
```bash
# Connect to database
docker-compose exec postgres psql -U postgres -d facesearch

# Check query performance
EXPLAIN ANALYZE SELECT * FROM image WHERE user_id = 1;

# List slow queries
SELECT query, calls, mean_time FROM pg_stat_statements ORDER BY mean_time DESC;
```

### Frontend Performance
```bash
# Build analysis
cd frontend && npm run build
npm run analyze

# Lighthouse report
npm run audit
```

---

## Best Practices

### ✅ Do
- Write tests for new features
- Use type hints in Python
- Use TypeScript in frontend
- Keep functions small and focused
- Document complex logic
- Use meaningful variable names
- Handle errors gracefully
- Log important events
- Review before committing

### ❌ Don't
- Hardcode secrets
- Write code without tests
- Ignore linting errors
- Use `any` type in TypeScript
- Write functions >100 lines
- Skip error handling
- Make breaking changes without discussion
- Commit without testing
- Use deprecated libraries

---

## Tools & Extensions

### VS Code Extensions
- Python
- TypeScript Vue Plugin
- ESLint
- Prettier
- REST Client
- GitLens
- Docker
- Kubernetes

### VS Code Settings (`.vscode/settings.json`)
```json
{
  "python.formatting.provider": "black",
  "editor.formatOnSave": true,
  "editor.defaultFormatter": "esbenp.prettier-vscode",
  "eslint.autoFixOnSave": true
}
```

---

## Getting Unstuck

### Common Issues

**Port Already in Use**
```bash
# macOS/Linux
lsof -i :3000
kill -9 <PID>

# Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F
```

**Docker Build Fails**
```bash
docker-compose build --no-cache
```

**Database Locked**
```bash
docker-compose down -v
docker-compose up -d
```

**Dependencies Outdated**
```bash
# Backend
pip install --upgrade -r requirements.txt

# Frontend
npm update
```

### Getting Help
1. Check logs first
2. Search documentation
3. Check GitHub issues
4. Ask in team chat
5. Create new issue with context

---

**Happy coding! 🚀**
