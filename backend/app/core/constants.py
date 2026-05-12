#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Constants used throughout the application
"""

# User roles
class UserRole:
    ADMIN = "admin"
    MODERATOR = "moderator"
    USER = "user"
    DEVELOPER = "developer"


# Subscription tiers
class SubscriptionTier:
    FREE = "free"
    PROFESSIONAL = "professional"
    ENTERPRISE = "enterprise"


# Search status
class SearchStatus:
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"


# Image indexing status
class IndexingStatus:
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    PARTIAL = "partial"  # Some faces failed but others succeeded


# Face detection confidence levels
class ConfidenceLevel:
    LOW = 0.3
    MEDIUM = 0.5
    HIGH = 0.7
    VERY_HIGH = 0.9


# Webhook event types
class WebhookEvent:
    IMAGE_INDEXED = "image.indexed"
    IMAGE_FAILED = "image.failed"
    SEARCH_COMPLETED = "search.completed"
    QUOTA_EXCEEDED = "quota.exceeded"
    PAYMENT_RECEIVED = "payment.received"
    PAYMENT_FAILED = "payment.failed"


# Cache key patterns
class CacheKeys:
    USER_PREFIX = "user:{user_id}"
    API_KEY_PREFIX = "api_key:{api_key}"
    FACE_EMBEDDINGS_PREFIX = "embeddings:{face_id}"
    SEARCH_RESULT_PREFIX = "search:{user_id}:{query_id}"
    RATE_LIMIT_PREFIX = "ratelimit:{key}:{window}"
    SESSION_PREFIX = "session:{session_id}"


# Error messages
class ErrorMessages:
    INVALID_CREDENTIALS = "Invalid email or password"
    USER_NOT_FOUND = "User not found"
    USER_ALREADY_EXISTS = "User with this email already exists"
    INVALID_TOKEN = "Invalid or expired token"
    INSUFFICIENT_QUOTA = "Insufficient quota for this operation"
    IMAGE_TOO_LARGE = "Image size exceeds maximum allowed size"
    NO_FACES_DETECTED = "No faces detected in the image"
    INVALID_API_KEY = "Invalid API key"
    API_KEY_DISABLED = "API key is disabled"
    WEBHOOK_NOT_FOUND = "Webhook not found"
    RATE_LIMIT_EXCEEDED = "Rate limit exceeded"


# Pagination defaults
class Pagination:
    DEFAULT_SKIP = 0
    DEFAULT_LIMIT = 20
    MAX_LIMIT = 100


# File upload
class FileUpload:
    ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}
    MAX_FILE_SIZE_MB = 25
    MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024


# Vector database
class VectorDB:
    EMBEDDING_DIMENSION = 512
    SIMILARITY_THRESHOLD = 0.6
    DEFAULT_LIMIT = 10
    MAX_LIMIT = 100


# Rate limits (requests per minute)
class RateLimits:
    ANONYMOUS = 10
    FREE_USER = 60
    PROFESSIONAL = 300
    ENTERPRISE = 1000
