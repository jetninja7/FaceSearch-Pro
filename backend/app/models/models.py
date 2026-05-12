#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
SQLAlchemy models for FaceSearch Pro
Defines all database tables and relationships
"""

from datetime import datetime, timezone
from typing import Optional
import uuid

from sqlalchemy import (
    Column, String, Integer, Float, Boolean, DateTime,
    ForeignKey, Index, Text, JSON, Numeric,
    UniqueConstraint, CheckConstraint
)
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID, ARRAY

from app.core.database import Base


class User(Base):
    """User accounts"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(UUID(as_uuid=True), default=uuid.uuid4, unique=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    first_name = Column(String(100))
    last_name = Column(String(100))
    avatar_url = Column(String(512))
    
    # Account status
    is_active = Column(Boolean, default=True, index=True)
    is_verified = Column(Boolean, default=False)
    is_admin = Column(Boolean, default=False)
    role = Column(String(50), default="user")
    
    # OAuth
    google_id = Column(String(255), unique=True, nullable=True)
    oauth_provider = Column(String(50), nullable=True)
    
    # Account settings
    theme_preference = Column(String(10), default="system")  # light, dark, system
    language = Column(String(10), default="en")
    two_factor_enabled = Column(Boolean, default=False)
    
    # Timestamps
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False, index=True)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)
    last_login_at = Column(DateTime, nullable=True)
    
    # Relationships
    api_keys = relationship("APIKey", back_populates="user", cascade="all, delete-orphan")
    subscriptions = relationship("Subscription", back_populates="user", cascade="all, delete-orphan")
    images = relationship("Image", back_populates="user", cascade="all, delete-orphan")
    search_queries = relationship("SearchQuery", back_populates="user", cascade="all, delete-orphan")
    webhooks = relationship("Webhook", back_populates="user", cascade="all, delete-orphan")
    audit_logs = relationship("AuditLog", back_populates="user")
    
    __table_args__ = (
        Index("ix_users_email_active", "email", "is_active"),
        Index("ix_users_created_at", "created_at"),
    )


class APIKey(Base):
    """Developer API keys"""
    __tablename__ = "api_keys"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    key_hash = Column(String(255), unique=True, nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    
    # Key status
    is_active = Column(Boolean, default=True, index=True)
    last_used_at = Column(DateTime, nullable=True)
    
    # Rate limiting
    rate_limit = Column(Integer, default=100)  # requests per minute
    
    # Timestamps
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    expires_at = Column(DateTime, nullable=True)
    
    # Relationships
    user = relationship("User", back_populates="api_keys")
    
    __table_args__ = (
        Index("ix_api_keys_user_active", "user_id", "is_active"),
    )


class Subscription(Base):
    """User subscription information"""
    __tablename__ = "subscriptions"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, unique=True)
    tier = Column(String(50), default="free")  # free, professional, enterprise
    
    # Stripe information
    stripe_customer_id = Column(String(255), unique=True, nullable=True, index=True)
    stripe_subscription_id = Column(String(255), unique=True, nullable=True)
    stripe_product_id = Column(String(255))
    stripe_price_id = Column(String(255))
    
    # Billing cycle
    current_period_start = Column(DateTime, nullable=True)
    current_period_end = Column(DateTime, nullable=True)
    cancel_at_period_end = Column(Boolean, default=False)
    
    # Status
    status = Column(String(50), default="active")  # active, canceled, expired, past_due
    
    # Usage tracking
    monthly_searches_used = Column(Integer, default=0)
    monthly_indexes_used = Column(Integer, default=0)
    
    # Timestamps
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    
    # Relationships
    user = relationship("User", back_populates="subscriptions")


class Image(Base):
    """Uploaded images metadata"""
    __tablename__ = "images"

    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(UUID(as_uuid=True), default=uuid.uuid4, unique=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    
    # Image information
    filename = Column(String(255), nullable=False)
    s3_key = Column(String(512), nullable=False)
    s3_url = Column(String(1024), nullable=False)
    
    # Metadata
    file_size = Column(Integer)  # bytes
    width = Column(Integer)
    height = Column(Integer)
    mime_type = Column(String(50))
    checksum = Column(String(64), index=True)  # SHA-256 hash for deduplication
    
    # Processing status
    processing_status = Column(String(50), default="pending")  # pending, processing, completed, failed
    processing_error = Column(Text)
    
    # Timestamps
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False, index=True)
    processed_at = Column(DateTime, nullable=True)
    
    # Relationships
    user = relationship("User", back_populates="images")
    faces = relationship("Face", back_populates="image", cascade="all, delete-orphan")
    
    __table_args__ = (
        Index("ix_images_user_created", "user_id", "created_at"),
        Index("ix_images_checksum", "checksum"),
    )


class Face(Base):
    """Detected faces in images"""
    __tablename__ = "faces"

    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(UUID(as_uuid=True), default=uuid.uuid4, unique=True, nullable=False)
    image_id = Column(Integer, ForeignKey("images.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    
    # Face location (bounding box)
    x = Column(Float, nullable=False)
    y = Column(Float, nullable=False)
    width = Column(Float, nullable=False)
    height = Column(Float, nullable=False)
    
    # Detection confidence
    confidence = Column(Float, nullable=False)
    
    # Embedding information
    embedding_stored = Column(Boolean, default=False)
    qdrant_point_id = Column(String(255), unique=True, nullable=True)  # UUID in Qdrant
    
    # Timestamps
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    
    # Relationships
    image = relationship("Image", back_populates="faces")
    
    __table_args__ = (
        Index("ix_faces_user_image", "user_id", "image_id"),
        Index("ix_faces_qdrant_id", "qdrant_point_id"),
    )


class SearchQuery(Base):
    """Search query history"""
    __tablename__ = "search_queries"

    id = Column(Integer, primary_key=True, index=True)
    uuid = Column(UUID(as_uuid=True), default=uuid.uuid4, unique=True, nullable=False)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    image_id = Column(Integer, ForeignKey("images.id", ondelete="SET NULL"), nullable=True)
    
    # Index being searched
    index_name = Column(String(255), nullable=False)
    
    # Search parameters
    similarity_threshold = Column(Float, default=0.6)
    limit = Column(Integer, default=10)
    
    # Results
    results_count = Column(Integer, default=0)
    face_match_count = Column(Integer, default=0)
    
    # Timestamps
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False, index=True)
    
    # Relationships
    user = relationship("User", back_populates="search_queries")
    results = relationship("SearchResult", back_populates="query", cascade="all, delete-orphan")
    
    __table_args__ = (
        Index("ix_search_queries_user_created", "user_id", "created_at"),
    )


class SearchResult(Base):
    """Individual search results"""
    __tablename__ = "search_results"

    id = Column(Integer, primary_key=True, index=True)
    query_id = Column(Integer, ForeignKey("search_queries.id", ondelete="CASCADE"), nullable=False, index=True)
    matched_face_id = Column(Integer, ForeignKey("faces.id", ondelete="CASCADE"), nullable=False, index=True)
    
    # Similarity score
    similarity_score = Column(Float, nullable=False)
    rank = Column(Integer, nullable=False)
    
    # Timestamps
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    
    # Relationships
    query = relationship("SearchQuery", back_populates="results")
    
    __table_args__ = (
        Index("ix_search_results_query", "query_id"),
    )


class Webhook(Base):
    """User-configured webhooks"""
    __tablename__ = "webhooks"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    
    # Webhook configuration
    url = Column(String(1024), nullable=False)
    secret = Column(String(255), nullable=False)
    events = Column(ARRAY(String), nullable=False)  # Array of event types
    
    # Status
    is_active = Column(Boolean, default=True)
    last_triggered_at = Column(DateTime, nullable=True)
    last_error = Column(Text)
    
    # Timestamps
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))
    
    # Relationships
    user = relationship("User", back_populates="webhooks")
    
    __table_args__ = (
        Index("ix_webhooks_user_active", "user_id", "is_active"),
    )


class AuditLog(Base):
    """System audit trail"""
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="SET NULL"), nullable=True, index=True)
    
    # Action details
    action = Column(String(100), nullable=False, index=True)
    resource_type = Column(String(100), nullable=False)
    resource_id = Column(String(255))
    details = Column(JSON)
    
    # IP and user agent
    ip_address = Column(String(45))
    user_agent = Column(String(512))
    
    # Timestamp
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False, index=True)
    
    # Relationships
    user = relationship("User", back_populates="audit_logs")
    
    __table_args__ = (
        Index("ix_audit_logs_user_action", "user_id", "action"),
        Index("ix_audit_logs_created", "created_at"),
    )


class Payment(Base):
    """Payment transaction records"""
    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False, index=True)
    
    # Payment information
    stripe_charge_id = Column(String(255), unique=True, nullable=True)
    stripe_invoice_id = Column(String(255), unique=True, nullable=True)
    
    # Amount
    amount = Column(Numeric(10, 2), nullable=False)
    currency = Column(String(3), default="USD")
    
    # Status
    status = Column(String(50), default="pending")  # pending, completed, failed, refunded
    
    # Description
    description = Column(Text)
    error_message = Column(Text)
    
    # Timestamps
    created_at = Column(DateTime, default=lambda: datetime.now(timezone.utc), nullable=False, index=True)
    completed_at = Column(DateTime, nullable=True)
    
    __table_args__ = (
        Index("ix_payments_user_status", "user_id", "status"),
    )
