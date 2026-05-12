#!/bin/bash
# Setup script for local development

set -e

echo "🚀 FaceSearch Pro - Local Development Setup"
echo "==========================================="
echo ""

# Check prerequisites
echo "📋 Checking prerequisites..."

if ! command -v docker &> /dev/null; then
    echo "❌ Docker is not installed. Please install Docker first."
    exit 1
fi

if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose is not installed. Please install Docker Compose first."
    exit 1
fi

if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install Git first."
    exit 1
fi

echo "✅ All prerequisites found"
echo ""

# Create .env file
echo "🔧 Setting up environment variables..."
if [ ! -f .env.local ]; then
    cp .env.example .env.local
    echo "✅ Created .env.local from template"
    echo "   Please update .env.local with your configuration"
else
    echo "ℹ️  .env.local already exists"
fi

echo ""

# Build Docker images
echo "🐳 Building Docker images..."
docker-compose build

echo ""

# Start services
echo "▶️  Starting services..."
docker-compose up -d

echo ""

# Wait for services to be healthy
echo "⏳ Waiting for services to be ready..."
sleep 10

# Check service health
echo "🏥 Checking service health..."

for service in postgres redis qdrant backend frontend; do
    if docker-compose ps $service | grep -q "Up"; then
        echo "✅ $service is running"
    else
        echo "❌ $service failed to start"
    fi
done

echo ""

# Apply database migrations
echo "📦 Applying database migrations..."
docker-compose exec -T backend alembic upgrade head

echo ""

# Create admin user
echo "👤 Creating admin user..."
docker-compose exec -T backend python -m app.scripts.create_admin \
    --email admin@example.com \
    --password admin123 || true

echo ""

# Summary
echo "✅ Setup Complete!"
echo ""
echo "🌐 Services are running at:"
echo "   Frontend:  http://localhost:3000"
echo "   Backend:   http://localhost:8000"
echo "   API Docs:  http://localhost:8000/docs"
echo "   Grafana:   http://localhost:3001 (admin/admin)"
echo ""
echo "🔧 Next steps:"
echo "   1. Open http://localhost:3000 in your browser"
echo "   2. Sign up or login with admin@example.com / admin123"
echo "   3. Start developing!"
echo ""
echo "📚 Useful commands:"
echo "   docker-compose logs -f backend    # View backend logs"
echo "   docker-compose logs -f frontend   # View frontend logs"
echo "   docker-compose down               # Stop all services"
echo "   npm run dev -w frontend           # Dev frontend separately"
echo "   cd backend && python -m uvicorn app.main:app --reload  # Dev backend"
echo ""
