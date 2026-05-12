# Deployment Guide

## Prerequisites

- AWS account with appropriate permissions
- Docker and Docker Compose installed locally
- kubectl CLI installed
- Helm 3+ (optional, for package management)
- Terraform (optional, for infrastructure as code)

## Local Development Setup

### 1. Clone and Setup

```bash
git clone https://github.com/your-org/facesearch-pro.git
cd facesearch-pro

# Copy environment template
cp .env.example .env.local

# Create docker network
docker network create facesearch-network
```

### 2. Start Services with Docker Compose

```bash
# Build images
docker-compose build

# Start all services
docker-compose up -d

# View logs
docker-compose logs -f backend

# Stop services
docker-compose down
```

### 3. Database Setup

```bash
# Apply migrations
docker-compose exec backend alembic upgrade head

# Create seed data
docker-compose exec backend python -m app.scripts.seed_data

# Create admin user
docker-compose exec backend python -m app.scripts.create_admin
```

### 4. Test Local Installation

```bash
# API health check
curl http://localhost:8000/health

# Frontend
open http://localhost:3000

# API docs
open http://localhost:8000/docs

# Grafana
open http://localhost:3001 # admin/admin
```

---

## Staging Deployment (AWS EKS)

### 1. Prepare AWS Infrastructure

```bash
# Set variables
export AWS_REGION=us-east-1
export EKS_CLUSTER_NAME=facesearch-staging
export AWS_ACCOUNT_ID=123456789012

# Create EKS cluster
eksctl create cluster \
  --name $EKS_CLUSTER_NAME \
  --region $AWS_REGION \
  --nodegroup-name standard-workers \
  --node-type t3.medium \
  --nodes 3 \
  --nodes-min 3 \
  --nodes-max 10

# Configure kubectl
aws eks update-kubeconfig \
  --region $AWS_REGION \
  --name $EKS_CLUSTER_NAME
```

### 2. Create ECR Repositories

```bash
# Backend
aws ecr create-repository \
  --repository-name facesearch/backend \
  --region $AWS_REGION

# Frontend
aws ecr create-repository \
  --repository-name facesearch/frontend \
  --region $AWS_REGION
```

### 3. Build and Push Images

```bash
# Login to ECR
aws ecr get-login-password --region $AWS_REGION | \
  docker login --username AWS --password-stdin \
  $AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com

# Build backend
docker build -f backend/Dockerfile \
  -t facesearch/backend:latest \
  -t $AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com/facesearch/backend:latest \
  ./backend

docker push $AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com/facesearch/backend:latest

# Build frontend
docker build -f frontend/Dockerfile \
  -t facesearch/frontend:latest \
  -t $AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com/facesearch/frontend:latest \
  ./frontend

docker push $AWS_ACCOUNT_ID.dkr.ecr.$AWS_REGION.amazonaws.com/facesearch/frontend:latest
```

### 4. Create RDS Database

```bash
# Create RDS instance
aws rds create-db-instance \
  --db-instance-identifier facesearch-staging \
  --db-instance-class db.t3.medium \
  --engine postgres \
  --master-username postgres \
  --master-user-password YOUR_SECURE_PASSWORD \
  --allocated-storage 100 \
  --backup-retention-period 7 \
  --multi-az false \
  --publicly-accessible false \
  --region $AWS_REGION

# Get endpoint
aws rds describe-db-instances \
  --db-instance-identifier facesearch-staging \
  --region $AWS_REGION \
  --query 'DBInstances[0].Endpoint.Address'
```

### 5. Create ElastiCache (Redis)

```bash
aws elasticache create-cache-cluster \
  --cache-cluster-id facesearch-staging \
  --cache-node-type cache.t3.micro \
  --engine redis \
  --num-cache-nodes 1 \
  --auto-failover-enabled false \
  --region $AWS_REGION
```

### 6. Deploy to Kubernetes

```bash
# Create namespace
kubectl create namespace facesearch

# Create secrets
kubectl create secret generic facesearch-secrets \
  --from-literal=DATABASE_URL="postgresql://..." \
  --from-literal=REDIS_URL="redis://..." \
  --from-literal=JWT_SECRET_KEY="..." \
  --from-literal=AWS_ACCESS_KEY_ID="..." \
  --from-literal=AWS_SECRET_ACCESS_KEY="..." \
  -n facesearch

# Apply manifests
kubectl apply -f infrastructure/kubernetes/deployment.yaml

# Verify deployment
kubectl get pods -n facesearch
kubectl get services -n facesearch
```

### 7. Setup Ingress and DNS

```bash
# Install NGINX Ingress Controller
helm repo add ingress-nginx https://kubernetes.github.io/ingress-nginx
helm install ingress-nginx ingress-nginx/ingress-nginx \
  --namespace ingress-nginx \
  --create-namespace

# Get Load Balancer endpoint
kubectl get svc -n ingress-nginx

# Update Route53 DNS
aws route53 change-resource-record-sets \
  --hosted-zone-id Z1234567890ABC \
  --change-batch file://dns-changes.json
```

---

## Production Deployment

### 1. Pre-deployment Checklist

- [ ] Environment variables configured
- [ ] Database backups enabled
- [ ] SSL/TLS certificates issued
- [ ] Monitoring and alerts setup
- [ ] Disaster recovery plan documented
- [ ] Load tests passed
- [ ] Security audit completed

### 2. Production Kubernetes Manifests

Use high availability configuration:

```yaml
# Deploy with multiple replicas
replicas: 5

# Resource limits
resources:
  requests:
    cpu: 1000m
    memory: 1Gi
  limits:
    cpu: 2000m
    memory: 2Gi

# Horizontal Pod Autoscaler
minReplicas: 5
maxReplicas: 50
targetCPUUtilizationPercentage: 70
```

### 3. Database Considerations

```bash
# Enable Multi-AZ for RDS
aws rds modify-db-instance \
  --db-instance-identifier facesearch-prod \
  --multi-az \
  --apply-immediately

# Enable automated backups
aws rds modify-db-instance \
  --db-instance-identifier facesearch-prod \
  --backup-retention-period 30 \
  --copy-tags-to-snapshot
```

### 4. Setup Monitoring

```bash
# Create CloudWatch Dashboard
aws cloudwatch put-dashboard \
  --dashboard-name FaceSearchPro \
  --dashboard-body file://dashboard.json

# Create SNS Topic for alerts
aws sns create-topic --name facesearch-alerts

# Create CloudWatch Alarms
aws cloudwatch put-metric-alarm \
  --alarm-name facesearch-high-error-rate \
  --alarm-description "Alert when error rate > 5%" \
  --metric-name ErrorRate \
  --namespace FaceSearchPro \
  --statistic Average \
  --period 300 \
  --threshold 5 \
  --comparison-operator GreaterThanThreshold
```

### 5. Setup Logging

```bash
# Create CloudWatch Log Group
aws logs create-log-group --log-group-name /facesearch/prod/backend

# Create Log Stream
aws logs create-log-stream \
  --log-group-name /facesearch/prod/backend \
  --log-stream-name main

# Configure fluentd to send logs to CloudWatch
```

### 6. Blue-Green Deployment

```bash
# Create new deployment (green)
kubectl apply -f backend-green-deployment.yaml

# Wait for health checks to pass
kubectl wait --for=condition=ready pod \
  -l app=backend,version=green \
  --timeout=300s

# Switch traffic to green
kubectl patch service backend-service \
  -p '{"spec":{"selector":{"version":"green"}}}'

# Delete old deployment (blue)
kubectl delete deployment backend-blue
```

---

## Vercel Deployment (Frontend)

### 1. Connect Repository

```bash
# Install Vercel CLI
npm install -g vercel

# Login to Vercel
vercel login

# Link project
cd frontend
vercel --prod
```

### 2. Environment Variables

Set in Vercel dashboard:
- `NEXT_PUBLIC_API_BASE_URL`
- `NEXT_PUBLIC_STRIPE_PUBLIC_KEY`
- `NEXT_PUBLIC_GOOGLE_CLIENT_ID`

### 3. Deploy

```bash
# Automatic on push to main
# Or manual deployment
vercel deploy --prod
```

---

## Rollback Procedures

### Kubernetes Rollback

```bash
# View rollout history
kubectl rollout history deployment/backend -n facesearch

# Rollback to previous version
kubectl rollout undo deployment/backend -n facesearch

# Rollback to specific revision
kubectl rollout undo deployment/backend -n facesearch --to-revision=2

# Check status
kubectl rollout status deployment/backend -n facesearch
```

---

## Performance Tuning

### Database

```sql
-- Create indexes
CREATE INDEX idx_images_user_created ON images(user_id, created_at);
CREATE INDEX idx_faces_user_image ON faces(user_id, image_id);

-- Enable query parallelization
ALTER DATABASE facesearch SET max_parallel_workers_per_gather = 2;
```

### Caching

```python
# Redis caching strategy
CACHE_TTL = 3600  # 1 hour for search results
CACHE_USER_TTL = 1800  # 30 minutes for user data
```

### Connection Pooling

```python
# pgBouncer configuration
pool_mode = transaction
max_client_conn = 1000
default_pool_size = 25
```

---

## Disaster Recovery

### Backup Strategy

```bash
# Daily automated backups
aws rds create-db-snapshot \
  --db-instance-identifier facesearch-prod \
  --db-snapshot-identifier facesearch-prod-daily-$(date +%Y%m%d)

# Cross-region backup
aws rds copy-db-snapshot \
  --source-db-snapshot-identifier facesearch-prod-daily-20240116 \
  --target-db-snapshot-identifier facesearch-prod-backup-us-west-2 \
  --destination-region us-west-2
```

### Recovery Procedures

1. **Database Recovery**: Restore from RDS snapshot
2. **Kubernetes Recovery**: Re-deploy using saved manifests
3. **Data Recovery**: Use S3 versioning for images

---

## Security Hardening

### Network Security

```bash
# Create security group
aws ec2 create-security-group \
  --group-name facesearch-prod \
  --description "FaceSearch Pro production"

# Allow only necessary ports
aws ec2 authorize-security-group-ingress \
  --group-name facesearch-prod \
  --protocol tcp --port 443 --cidr 0.0.0.0/0
```

### SSL/TLS

```bash
# Using cert-manager
kubectl apply -f https://github.com/cert-manager/cert-manager/releases/download/v1.13.0/cert-manager.yaml

# Create certificate
kubectl apply -f - <<EOF
apiVersion: cert-manager.io/v1
kind: Certificate
metadata:
  name: facesearch-tls
  namespace: facesearch
spec:
  secretName: facesearch-tls
  issuerRef:
    name: letsencrypt-prod
  dnsNames:
  - api.facesearch.pro
EOF
```

---

## Troubleshooting

### Check Logs

```bash
# Kubernetes logs
kubectl logs -f deployment/backend -n facesearch

# Last 100 lines
kubectl logs --tail=100 deployment/backend -n facesearch

# Previous pod logs
kubectl logs -p deployment/backend -n facesearch
```

### Database Connectivity

```bash
# Test connection
psql postgresql://user:pass@host:5432/facesearch -c "SELECT 1"

# Check connection pool status
SELECT count(*) FROM pg_stat_activity;
```

### Performance Analysis

```bash
# Check slow queries
SELECT query, calls, mean_time FROM pg_stat_statements ORDER BY mean_time DESC;

# Monitor system resources
kubectl top nodes
kubectl top pods -n facesearch
```

---

## Cost Optimization

1. **Use Spot Instances** for non-critical workers
2. **Enable Auto-scaling** based on metrics
3. **Optimize Database** instance size
4. **Use S3 Intelligent-Tiering** for image storage
5. **Implement Caching** to reduce database load

---

## Support and Monitoring

- **Grafana Dashboard**: http://monitoring.facesearch.pro
- **CloudWatch**: AWS Console
- **Logs**: CloudWatch Logs or ELK Stack
- **Alerts**: PagerDuty/Slack integration
