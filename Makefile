# FaceSearch Pro - Makefile for common tasks
# Usage: make help

.PHONY: help setup dev down logs test lint format clean docker-build

# Colors for output
BLUE := \033[0;34m
GREEN := \033[0;32m
YELLOW := \033[0;33m
NC := \033[0m # No Color

help: ## Show this help message
	@echo "$(BLUE)FaceSearch Pro - Available Commands$(NC)"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "$(GREEN)make %-20s$(NC) %s\n", $$1, $$2}'

# Development
setup: ## Initial setup (clone, env, build)
	@echo "$(BLUE)Setting up FaceSearch Pro...$(NC)"
	@cp .env.example .env.local
	@docker-compose build
	@docker-compose up -d
	@echo "$(GREEN)✓ Setup complete! Access at http://localhost:3000$(NC)"

dev: ## Start development environment
	@echo "$(BLUE)Starting development services...$(NC)"
	@docker-compose up -d
	@echo "$(GREEN)✓ Services running$(NC)"

down: ## Stop all services
	@echo "$(BLUE)Stopping services...$(NC)"
	@docker-compose down
	@echo "$(GREEN)✓ Services stopped$(NC)"

clean: ## Remove all services and volumes (WARNING: data loss!)
	@echo "$(YELLOW)WARNING: This will delete all data!$(NC)"
	@read -p "Are you sure? (y/N) " -n 1 -r; \
	echo; \
	if [[ $$REPLY =~ ^[Yy]$$ ]]; then \
		docker-compose down -v; \
		echo "$(GREEN)✓ Cleaned$(NC)"; \
	fi

# Docker
docker-build: ## Build Docker images
	@echo "$(BLUE)Building Docker images...$(NC)"
	@docker-compose build

docker-rebuild: ## Rebuild Docker images (no cache)
	@echo "$(BLUE)Rebuilding Docker images...$(NC)"
	@docker-compose build --no-cache

# Logs
logs: ## View logs from all services
	@docker-compose logs -f

logs-backend: ## View backend logs
	@docker-compose logs -f backend

logs-frontend: ## View frontend logs
	@docker-compose logs -f frontend

logs-db: ## View database logs
	@docker-compose logs -f postgres

# Database
db-migrate: ## Apply database migrations
	@echo "$(BLUE)Applying migrations...$(NC)"
	@docker-compose exec backend alembic upgrade head
	@echo "$(GREEN)✓ Migrations applied$(NC)"

db-rollback: ## Rollback last migration
	@echo "$(BLUE)Rolling back migration...$(NC)"
	@docker-compose exec backend alembic downgrade -1
	@echo "$(GREEN)✓ Rolled back$(NC)"

db-shell: ## Open database shell
	@docker-compose exec postgres psql -U postgres -d facesearch

db-backup: ## Create database backup
	@docker-compose exec postgres pg_dump -U postgres facesearch > backup-$(shell date +%Y%m%d-%H%M%S).sql
	@echo "$(GREEN)✓ Backup created$(NC)"

# Testing
test: ## Run all tests
	@echo "$(BLUE)Running tests...$(NC)"
	@cd backend && pytest tests/ --cov=app -v
	@cd frontend && npm run test
	@echo "$(GREEN)✓ Tests complete$(NC)"

test-backend: ## Run backend tests
	@echo "$(BLUE)Running backend tests...$(NC)"
	@cd backend && pytest tests/ --cov=app -v

test-frontend: ## Run frontend tests
	@echo "$(BLUE)Running frontend tests...$(NC)"
	@cd frontend && npm run test

test-e2e: ## Run E2E tests
	@echo "$(BLUE)Running E2E tests...$(NC)"
	@cd frontend && npm run test:e2e

# Code Quality
lint: ## Lint all code
	@echo "$(BLUE)Linting code...$(NC)"
	@cd backend && flake8 app && echo "$(GREEN)Backend: ✓$(NC)"
	@cd frontend && npm run lint && echo "$(GREEN)Frontend: ✓$(NC)"

format: ## Format all code
	@echo "$(BLUE)Formatting code...$(NC)"
	@cd backend && black app && echo "$(GREEN)Backend: ✓$(NC)"
	@cd frontend && npx prettier --write src && echo "$(GREEN)Frontend: ✓$(NC)"

# Backend Development
backend-shell: ## SSH into backend container
	@docker-compose exec backend bash

backend-install: ## Install Python dependencies
	@docker-compose exec backend pip install -r requirements.txt

backend-makemigrations: ## Create new migration
	@docker-compose exec backend alembic revision --autogenerate -m "$(message)"

# Frontend Development
frontend-shell: ## SSH into frontend container
	@docker-compose exec frontend bash

frontend-install: ## Install npm dependencies
	@docker-compose exec frontend npm install

frontend-build: ## Build frontend for production
	@cd frontend && npm run build

# API & Services
api-health: ## Check API health status
	@curl -s http://localhost:8000/health | jq . || echo "API not responding"

api-docs: ## Open API documentation
	@open http://localhost:8000/docs || echo "Open http://localhost:8000/docs in your browser"

grafana: ## Open Grafana dashboard
	@open http://localhost:3001 || echo "Open http://localhost:3001 in your browser"

frontend-open: ## Open frontend in browser
	@open http://localhost:3000 || echo "Open http://localhost:3000 in your browser"

# Git & CI/CD
commit: ## Create a proper commit (interactive)
	@echo "$(BLUE)Create commit message$(NC)"
	@echo "Format: <type>(<scope>): <subject>"
	@echo "Types: feat, fix, docs, style, refactor, test, chore"
	@read -p "Enter commit message: " msg; \
	git add -A && git commit -m "$$msg"

push: ## Push to repository
	@git push

pull: ## Pull from repository
	@git pull

status: ## Show git status
	@git status

# Utilities
info: ## Show project information
	@echo "$(BLUE)FaceSearch Pro - Project Information$(NC)"
	@echo ""
	@echo "Frontend: http://localhost:3000"
	@echo "Backend:  http://localhost:8000"
	@echo "API Docs: http://localhost:8000/docs"
	@echo "Grafana:  http://localhost:3001 (admin/admin)"
	@echo ""
	@docker-compose ps
	@echo ""
	@echo "Services:"
	@curl -s http://localhost:8000/health | jq '.services' || echo "API unavailable"

version: ## Show versions
	@echo "$(BLUE)Version Information$(NC)"
	@echo "Docker: $(shell docker --version)"
	@echo "Docker Compose: $(shell docker-compose --version)"
	@echo "Node: $(shell node --version 2>/dev/null || echo 'Not installed')"
	@echo "Python: $(shell python --version 2>/dev/null || echo 'Not installed')"
	@echo "Git: $(shell git --version)"

requirements: ## Check system requirements
	@echo "$(BLUE)Checking system requirements...$(NC)"
	@command -v docker >/dev/null && echo "$(GREEN)✓ Docker$(NC)" || echo "$(YELLOW)✗ Docker not found$(NC)"
	@command -v docker-compose >/dev/null && echo "$(GREEN)✓ Docker Compose$(NC)" || echo "$(YELLOW)✗ Docker Compose not found$(NC)"
	@command -v git >/dev/null && echo "$(GREEN)✓ Git$(NC)" || echo "$(YELLOW)✗ Git not found$(NC)"
	@command -v node >/dev/null && echo "$(GREEN)✓ Node.js$(NC)" || echo "$(YELLOW)✗ Node.js not found$(NC)"
	@command -v python >/dev/null && echo "$(GREEN)✓ Python$(NC)" || echo "$(YELLOW)✗ Python not found$(NC)"

.DEFAULT_GOAL := help
