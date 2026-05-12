#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Configuration management for FaceSearch Pro backend
Loads settings from environment variables with validation
"""

import os
from typing import Optional
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings with environment validation"""

    # Application
    APP_NAME: str = "FaceSearch Pro"
    APP_VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"
    DEBUG: bool = False
    LOG_LEVEL: str = "INFO"

    # Database
    DATABASE_URL: str = "postgresql://facesearch:facesearch_dev_password@postgres:5432/facesearch"
    DATABASE_ECHO: bool = False
    DATABASE_POOL_SIZE: int = 20
    DATABASE_MAX_OVERFLOW: int = 10
    DATABASE_POOL_PRE_PING: bool = True

    # Redis
    REDIS_URL: str = "redis://redis:6379/0"

    # Qdrant
    QDRANT_URL: str = "http://qdrant:6333"
    QDRANT_API_KEY: Optional[str] = None
    QDRANT_COLLECTION_PREFIX: str = "facesearch"

    # JWT
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRATION_HOURS: int = 24
    JWT_REFRESH_EXPIRATION_DAYS: int = 7

    # OAuth (Google)
    GOOGLE_CLIENT_ID: Optional[str] = None
    GOOGLE_CLIENT_SECRET: Optional[str] = None
    GOOGLE_REDIRECT_URL: Optional[str] = None

    # AWS S3
    AWS_ACCESS_KEY_ID: str = "minioadmin"
    AWS_SECRET_ACCESS_KEY: str = "minioadmin"
    AWS_S3_BUCKET: str = "facesearch-images"
    AWS_REGION: str = "us-east-1"
    AWS_S3_ENDPOINT_URL: Optional[str] = None

    # Stripe
    STRIPE_SECRET_KEY: Optional[str] = None
    STRIPE_PUBLIC_KEY: Optional[str] = None
    STRIPE_WEBHOOK_SECRET: Optional[str] = None

    # Email
    SENDGRID_API_KEY: Optional[str] = None
    SENDGRID_FROM_EMAIL: str = "noreply@facesearch.pro"

    # API Configuration
    API_TITLE: str = "FaceSearch Pro API"
    API_VERSION: str = "1.0.0"
    API_DESCRIPTION: str = "AI-powered face search platform"
    ALLOWED_ORIGINS: str = "http://localhost:3000,http://localhost:8000"
    API_PREFIX: str = "/api"
    API_V1_PREFIX: str = "/api/v1"

    # Rate Limiting
    RATE_LIMIT_REQUESTS: int = 100
    RATE_LIMIT_PERIOD: int = 60  # seconds

    # ML Models
    FACE_DETECTION_CONFIDENCE: float = 0.5
    EMBEDDING_DIMENSION: int = 512
    SIMILARITY_THRESHOLD: float = 0.6
    MAX_FACES_PER_IMAGE: int = 10
    IMAGE_MAX_SIZE_MB: int = 25

    # Celery
    CELERY_BROKER_URL: str = "redis://redis:6379/1"
    CELERY_RESULT_BACKEND: str = "redis://redis:6379/2"
    CELERY_TASK_TIME_LIMIT: int = 3600  # 1 hour
    CELERY_TASK_SOFT_TIME_LIMIT: int = 3300  # 55 minutes

    # Security
    BCRYPT_LOG_ROUNDS: int = 12
    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: list = ["GET", "POST", "PUT", "DELETE", "PATCH"]
    CORS_ALLOW_HEADERS: list = ["*"]

    # Feature Flags
    ENABLE_BATCH_PROCESSING: bool = True
    ENABLE_WEBHOOKS: bool = True
    ENABLE_OAUTH: bool = True
    ENABLE_STRIPE: bool = True

    # Default Quotas
    FREE_TIER_MONTHLY_SEARCHES: int = 100
    FREE_TIER_MONTHLY_INDEXES: int = 1000
    FREE_TIER_MAX_IMAGES: int = 10000
    PRO_TIER_MONTHLY_SEARCHES: int = 10000
    PRO_TIER_MONTHLY_INDEXES: int = 100000
    PRO_TIER_MAX_IMAGES: int = 1000000

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = True

    @property
    def get_allowed_origins(self) -> list:
        """Parse ALLOWED_ORIGINS string to list"""
        return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",")]

    @property
    def is_production(self) -> bool:
        """Check if running in production"""
        return self.ENVIRONMENT == "production"

    @property
    def is_development(self) -> bool:
        """Check if running in development"""
        return self.ENVIRONMENT == "development"


@lru_cache()
def get_settings() -> Settings:
    """Get cached settings instance"""
    return Settings()


# Export for convenience
settings = get_settings()
