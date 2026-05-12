# FaceSearch Pro - API Documentation

## Base URL

```
https://api.facesearch.pro/api/v1
```

## Authentication

All API requests (except `/auth/register` and `/auth/login`) require authentication using one of two methods:

### JWT Token (Bearer)

```bash
curl -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  https://api.facesearch.pro/api/v1/endpoint
```

### API Key

```bash
curl -H "Authorization: Bearer YOUR_API_KEY" \
  https://api.facesearch.pro/api/v1/endpoint
```

## Rate Limiting

Requests are rate-limited per user/API key:
- **Free tier**: 100 requests/minute
- **Professional**: 1,000 requests/minute
- **Enterprise**: Custom limits

Rate limit information is included in response headers:
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 87
X-RateLimit-Reset: 1609459200
```

## Error Responses

All error responses follow this format:

```json
{
  "error": "validation_error",
  "message": "Invalid request parameters",
  "details": [
    {
      "field": "email",
      "message": "Invalid email format"
    }
  ],
  "request_id": "req_1234567890"
}
```

### Common Error Codes

| Code | Status | Description |
|------|--------|-------------|
| `invalid_credentials` | 401 | Email or password is incorrect |
| `token_expired` | 401 | JWT token has expired |
| `unauthorized` | 403 | Not authorized for this resource |
| `not_found` | 404 | Resource not found |
| `validation_error` | 400 | Invalid request data |
| `rate_limit_exceeded` | 429 | Too many requests |
| `server_error` | 500 | Internal server error |

---

## Authentication Endpoints

### Register

Create a new user account.

**POST** `/auth/register`

```json
{
  "email": "user@example.com",
  "password": "SecurePassword123!",
  "first_name": "John",
  "last_name": "Doe"
}
```

**Response (201 Created)**
```json
{
  "id": 1,
  "uuid": "550e8400-e29b-41d4-a716-446655440000",
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "is_active": true,
  "is_verified": false,
  "created_at": "2024-01-15T10:30:00Z"
}
```

### Login

Authenticate and get tokens.

**POST** `/auth/login`

```json
{
  "email": "user@example.com",
  "password": "SecurePassword123!"
}
```

**Response (200 OK)**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "expires_in": 3600
}
```

### Refresh Token

Get a new access token using refresh token.

**POST** `/auth/refresh`

```json
{
  "refresh_token": "eyJhbGciOiJIUzI1NiIs..."
}
```

**Response (200 OK)**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer",
  "expires_in": 3600
}
```

### Get Current User

Get authenticated user information.

**GET** `/auth/me`

**Response (200 OK)**
```json
{
  "id": 1,
  "uuid": "550e8400-e29b-41d4-a716-446655440000",
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "avatar_url": "https://...",
  "is_active": true,
  "is_verified": true,
  "is_admin": false,
  "theme_preference": "dark",
  "language": "en",
  "created_at": "2024-01-15T10:30:00Z",
  "updated_at": "2024-01-15T10:30:00Z",
  "last_login_at": "2024-01-16T14:20:00Z"
}
```

---

## API Key Endpoints

### Create API Key

Generate a new API key for your account.

**POST** `/apikey/create`

**Required Headers:** Authorization Bearer

```json
{
  "name": "My Mobile App",
  "description": "For my mobile app",
  "rate_limit": 500
}
```

**Response (201 Created)**
```json
{
  "id": 5,
  "name": "My Mobile App",
  "description": "For my mobile app",
  "is_active": true,
  "rate_limit": 500,
  "created_at": "2024-01-16T15:30:00Z",
  "expires_at": null,
  "key": "sk_live_abc123xyz789..."
}
```

⚠️ **Important**: The API key is only shown once at creation. Save it securely!

### List API Keys

List all API keys for your account.

**GET** `/apikey/list`

**Response (200 OK)**
```json
[
  {
    "id": 1,
    "name": "Web App",
    "description": "Production web application",
    "is_active": true,
    "rate_limit": 1000,
    "last_used_at": "2024-01-16T14:30:00Z",
    "created_at": "2024-01-01T10:00:00Z"
  },
  {
    "id": 5,
    "name": "My Mobile App",
    "description": "For my mobile app",
    "is_active": true,
    "rate_limit": 500,
    "last_used_at": "2024-01-16T15:45:00Z",
    "created_at": "2024-01-16T15:30:00Z"
  }
]
```

### Delete API Key

Delete an API key (cannot be undone).

**DELETE** `/apikey/{key_id}`

**Response (200 OK)**
```json
{
  "message": "API key deleted successfully"
}
```

---

## Face Search Endpoints

### Upload Image for Indexing

Upload and index an image to find similar faces.

**POST** `/search`

**Content-Type:** multipart/form-data

**Parameters:**
- `file` (required): Image file (JPG, PNG, WebP)
- `index_name` (optional): Name of search index (default: "default")
- `similarity_threshold` (optional): Minimum similarity 0-1 (default: 0.6)
- `limit` (optional): Maximum results to return, 1-100 (default: 10)

**Example:**
```bash
curl -X POST https://api.facesearch.pro/api/v1/search \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -F "file=@query.jpg" \
  -F "index_name=my_index" \
  -F "limit=20"
```

**Response (200 OK)**
```json
{
  "id": 42,
  "uuid": "550e8400-e29b-41d4-a716-446655440000",
  "index_name": "my_index",
  "results_count": 3,
  "face_match_count": 5,
  "results": [
    {
      "face_id": 123,
      "image_id": 456,
      "image_url": "https://s3.amazonaws.com/...",
      "similarity_score": 0.92,
      "confidence": 0.98,
      "bounding_box": {
        "x": 100,
        "y": 120,
        "width": 80,
        "height": 100
      }
    },
    {
      "face_id": 124,
      "image_id": 457,
      "image_url": "https://s3.amazonaws.com/...",
      "similarity_score": 0.88,
      "confidence": 0.95,
      "bounding_box": {
        "x": 110,
        "y": 115,
        "width": 75,
        "height": 95
      }
    }
  ],
  "created_at": "2024-01-16T16:00:00Z"
}
```

### Index Images (Batch)

Upload multiple images to index for future searches.

**POST** `/index`

**Content-Type:** multipart/form-data

**Parameters:**
- `files` (required): Multiple image files
- `index_name` (optional): Index name (default: "default")

**Response (200 OK)**
```json
{
  "task_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "processing",
  "uploaded_count": 5,
  "message": "Images queued for processing"
}
```

### Get Search History

Retrieve your recent searches.

**GET** `/history?skip=0&limit=20`

**Response (200 OK)**
```json
{
  "total": 42,
  "skip": 0,
  "limit": 20,
  "items": [
    {
      "id": 42,
      "uuid": "550e8400-e29b-41d4-a716-446655440000",
      "index_name": "default",
      "results_count": 5,
      "face_match_count": 8,
      "created_at": "2024-01-16T16:00:00Z"
    }
  ]
}
```

### Delete Image

Remove an image and its indexed faces.

**DELETE** `/images/{image_id}`

**Response (200 OK)**
```json
{
  "message": "Image deleted successfully"
}
```

---

## Webhook Endpoints

### Create Webhook

Register a webhook for event notifications.

**POST** `/webhook/create`

```json
{
  "url": "https://your-domain.com/webhook",
  "events": ["image.indexed", "search.completed"],
  "secret": "optional_signing_secret"
}
```

**Response (201 Created)**
```json
{
  "id": 1,
  "url": "https://your-domain.com/webhook",
  "events": ["image.indexed", "search.completed"],
  "is_active": true,
  "created_at": "2024-01-16T16:30:00Z"
}
```

### Webhook Events

Events sent to your webhook URL:

**Event: image.indexed**
```json
{
  "event": "image.indexed",
  "timestamp": "2024-01-16T16:30:00Z",
  "data": {
    "image_id": 456,
    "faces_detected": 3,
    "processing_time_ms": 1200
  },
  "user_id": 1
}
```

**Event: search.completed**
```json
{
  "event": "search.completed",
  "timestamp": "2024-01-16T16:35:00Z",
  "data": {
    "search_id": 42,
    "results_count": 5,
    "search_time_ms": 350
  },
  "user_id": 1
}
```

---

## SDKs and Client Libraries

### Python SDK

```python
from facesearch import FaceSearchClient

client = FaceSearchClient(api_key="sk_live_...")

# Search for similar faces
results = client.search(
    image_path="photo.jpg",
    index_name="default",
    limit=10,
    threshold=0.6
)

for match in results:
    print(f"Similarity: {match.similarity_score:.2%}")
```

### JavaScript SDK

```javascript
import { FaceSearchClient } from 'facesearch-js';

const client = new FaceSearchClient({
  apiKey: 'sk_live_...'
});

// Search for similar faces
const results = await client.search({
  image: file, // File object
  indexName: 'default',
  limit: 10,
  threshold: 0.6
});

results.forEach(match => {
  console.log(`Similarity: ${(match.similarityScore * 100).toFixed(2)}%`);
});
```

### cURL Examples

**Search**
```bash
curl -X POST https://api.facesearch.pro/api/v1/search \
  -H "Authorization: Bearer sk_live_..." \
  -F "file=@photo.jpg" \
  -F "limit=10" \
  -F "threshold=0.6"
```

**Index Images**
```bash
curl -X POST https://api.facesearch.pro/api/v1/index \
  -H "Authorization: Bearer sk_live_..." \
  -F "files=@photo1.jpg" \
  -F "files=@photo2.jpg" \
  -F "index_name=my_index"
```

---

## Rate Limits & Quotas

### API Rate Limits

| Tier | Requests/Minute | Concurrent |
|------|-----------------|-----------|
| Free | 60 | 2 |
| Pro | 600 | 10 |
| Enterprise | Custom | Custom |

### Monthly Search Quotas

| Tier | Monthly Searches | Monthly Indexes | Image Storage |
|------|-----------------|-----------------|---------------|
| Free | 100 | 1,000 | 10 GB |
| Pro | 10,000 | 100,000 | 1 TB |
| Enterprise | Unlimited | Unlimited | Custom |

---

## Best Practices

1. **Use API Keys for production**, not user tokens
2. **Cache responses** when possible to reduce API calls
3. **Batch upload** multiple images for efficiency
4. **Handle rate limit errors** gracefully (HTTP 429)
5. **Keep API keys secure** - never commit them to version control
6. **Use webhooks** instead of polling for updates
7. **Verify webhook signatures** to ensure authenticity

---

## Support

- **Email**: support@facesearch.pro
- **Documentation**: https://docs.facesearch.pro
- **Status Page**: https://status.facesearch.pro
- **GitHub Issues**: https://github.com/facesearch-pro/api/issues
