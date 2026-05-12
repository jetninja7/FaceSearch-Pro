#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
API Key service for API key management
"""

import secrets
from typing import Optional
from sqlalchemy.orm import Session

from app.models import APIKey
from app.core.security import hash_api_key, verify_api_key


class APIKeyService:
    """Service for API key management"""
    
    @staticmethod
    def generate_api_key() -> str:
        """Generate a random API key"""
        return secrets.token_urlsafe(32)
    
    @staticmethod
    def create_api_key(
        db: Session,
        user_id: int,
        name: str,
        description: Optional[str] = None,
        rate_limit: int = 100
    ) -> tuple[str, APIKey]:
        """Create new API key for user"""
        # Generate unique key
        key = APIKeyService.generate_api_key()
        key_hash = hash_api_key(key)
        
        # Create database record
        db_key = APIKey(
            user_id=user_id,
            key_hash=key_hash,
            name=name,
            description=description,
            rate_limit=rate_limit,
            is_active=True
        )
        db.add(db_key)
        db.commit()
        db.refresh(db_key)
        
        return key, db_key
    
    @staticmethod
    def get_api_key_by_hash(db: Session, key_hash: str) -> Optional[APIKey]:
        """Get API key by hash"""
        return db.query(APIKey).filter(APIKey.key_hash == key_hash).first()
    
    @staticmethod
    def verify_api_key(db: Session, plain_key: str) -> Optional[APIKey]:
        """Verify API key and return if valid"""
        # Get all active keys (we need to check all since we only store hash)
        # In production, consider using a faster lookup mechanism
        keys = db.query(APIKey).filter(APIKey.is_active == True).all()
        
        for key in keys:
            if verify_api_key(plain_key, key.key_hash):
                return key
        
        return None
    
    @staticmethod
    def disable_api_key(db: Session, key_id: int) -> bool:
        """Disable API key"""
        key = db.query(APIKey).filter(APIKey.id == key_id).first()
        if not key:
            return False
        
        key.is_active = False
        db.commit()
        return True
    
    @staticmethod
    def delete_api_key(db: Session, key_id: int) -> bool:
        """Delete API key"""
        key = db.query(APIKey).filter(APIKey.id == key_id).first()
        if not key:
            return False
        
        db.delete(key)
        db.commit()
        return True
    
    @staticmethod
    def get_user_api_keys(db: Session, user_id: int):
        """Get all API keys for a user"""
        return db.query(APIKey).filter(APIKey.user_id == user_id).all()
