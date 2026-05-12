#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Pydantic schemas for request/response validation
"""

from typing import Optional, List, Any
from datetime import datetime
from pydantic import BaseModel, EmailStr, Field, validator
import uuid


# ============================================================================
# User Schemas
# ============================================================================

class UserBase(BaseModel):
    """Base user schema"""
    email: EmailStr
    first_name: Optional[str] = None
    last_name: Optional[str] = None


class UserRegister(UserBase):
    """User registration schema"""
    password: str = Field(..., min_length=8, max_length=128)
    
    @validator("password")
    def validate_password(cls, v):
        """Validate password strength"""
        if not any(char.isupper() for char in v):
            raise ValueError("Password must contain at least one uppercase letter")
        if not any(char.isdigit() for char in v):
            raise ValueError("Password must contain at least one digit")
        return v


class UserLogin(BaseModel):
    """User login schema"""
    email: EmailStr
    password: str


class UserUpdate(BaseModel):
    """User update schema"""
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    theme_preference: Optional[str] = None
    language: Optional[str] = None


class UserResponse(UserBase):
    """User response schema"""
    id: int
    uuid: uuid.UUID
    is_active: bool
    is_verified: bool
    is_admin: bool
    avatar_url: Optional[str] = None
    theme_preference: str
    language: str
    created_at: datetime
    updated_at: datetime
    last_login_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class UserDetailResponse(UserResponse):
    """Detailed user response with relationships"""
    subscriptions: List['SubscriptionResponse'] = []
    
    class Config:
        from_attributes = True


# ============================================================================
# Authentication Schemas
# ============================================================================

class TokenResponse(BaseModel):
    """Token response"""
    access_token: str
    refresh_token: Optional[str] = None
    token_type: str = "bearer"
    expires_in: int


class TokenRefreshRequest(BaseModel):
    """Token refresh request"""
    refresh_token: str


# ============================================================================
# API Key Schemas
# ============================================================================

class APIKeyCreate(BaseModel):
    """Create API key request"""
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    rate_limit: Optional[int] = Field(100, ge=1, le=10000)


class APIKeyResponse(BaseModel):
    """API key response"""
    id: int
    name: str
    description: Optional[str] = None
    is_active: bool
    rate_limit: int
    last_used_at: Optional[datetime] = None
    created_at: datetime
    expires_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class APIKeyCreateResponse(APIKeyResponse):
    """API key creation response (includes the key)"""
    key: str  # Only returned on creation


# ============================================================================
# Subscription Schemas
# ============================================================================

class SubscriptionResponse(BaseModel):
    """Subscription response"""
    id: int
    tier: str
    status: str
    current_period_start: Optional[datetime] = None
    current_period_end: Optional[datetime] = None
    monthly_searches_used: int
    monthly_indexes_used: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class SubscriptionUpdateRequest(BaseModel):
    """Subscription update request"""
    tier: str = Field(..., pattern="^(free|professional|enterprise)$")


# ============================================================================
# Image Schemas
# ============================================================================

class ImageResponse(BaseModel):
    """Image response"""
    id: int
    uuid: uuid.UUID
    filename: str
    s3_url: str
    file_size: int
    width: int
    height: int
    mime_type: str
    processing_status: str
    created_at: datetime
    processed_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class ImageDetailResponse(ImageResponse):
    """Detailed image response with faces"""
    faces: List['FaceResponse'] = []
    
    class Config:
        from_attributes = True


# ============================================================================
# Face Schemas
# ============================================================================

class FaceLocation(BaseModel):
    """Face bounding box"""
    x: float
    y: float
    width: float
    height: float


class FaceResponse(BaseModel):
    """Face response"""
    id: int
    uuid: uuid.UUID
    x: float
    y: float
    width: float
    height: float
    confidence: float
    embedding_stored: bool
    created_at: datetime
    
    class Config:
        from_attributes = True


# ============================================================================
# Search Schemas
# ============================================================================

class SearchRequest(BaseModel):
    """Search request"""
    index_name: str = Field(..., min_length=1, max_length=255)
    similarity_threshold: float = Field(0.6, ge=0.0, le=1.0)
    limit: int = Field(10, ge=1, le=100)


class SearchResultItem(BaseModel):
    """Individual search result"""
    face_id: int
    image_id: int
    image_url: str
    similarity_score: float
    confidence: float
    bounding_box: FaceLocation


class SearchResponse(BaseModel):
    """Search response"""
    id: int
    uuid: uuid.UUID
    index_name: str
    results_count: int
    face_match_count: int
    results: List[SearchResultItem]
    created_at: datetime
    
    class Config:
        from_attributes = True


# ============================================================================
# Webhook Schemas
# ============================================================================

class WebhookCreate(BaseModel):
    """Create webhook request"""
    url: str = Field(..., min_length=1, max_length=1024)
    events: List[str]
    secret: Optional[str] = None


class WebhookResponse(BaseModel):
    """Webhook response"""
    id: int
    url: str
    events: List[str]
    is_active: bool
    last_triggered_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class WebhookPayload(BaseModel):
    """Webhook payload"""
    event: str
    timestamp: datetime
    data: Any
    user_id: int


# ============================================================================
# Audit Log Schemas
# ============================================================================

class AuditLogResponse(BaseModel):
    """Audit log response"""
    id: int
    user_id: Optional[int] = None
    action: str
    resource_type: str
    resource_id: Optional[str] = None
    details: Optional[dict] = None
    ip_address: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


# ============================================================================
# Error Schemas
# ============================================================================

class ErrorDetail(BaseModel):
    """Error detail"""
    field: str
    message: str


class ErrorResponse(BaseModel):
    """Error response"""
    error: str
    message: str
    details: Optional[List[ErrorDetail]] = None
    request_id: Optional[str] = None


# ============================================================================
# Pagination Schemas
# ============================================================================

class PaginationParams(BaseModel):
    """Pagination parameters"""
    skip: int = Field(0, ge=0)
    limit: int = Field(20, ge=1, le=100)


class PaginatedResponse(BaseModel):
    """Paginated response"""
    total: int
    skip: int
    limit: int
    items: List[Any]


# ============================================================================
# Health Check Schemas
# ============================================================================

class HealthCheckResponse(BaseModel):
    """Health check response"""
    status: str
    version: str
    timestamp: datetime
    services: dict


# Update forward references for circular dependencies
UserDetailResponse.update_forward_refs()
ImageDetailResponse.update_forward_refs()
