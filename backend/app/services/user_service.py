#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
User service for user management
"""

from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import and_

from app.models import User, Subscription, APIKey
from app.schemas import UserRegister, UserUpdate, UserResponse
from app.core.security import hash_password, verify_password
from app.core.constants import SubscriptionTier


class UserService:
    """Service for user-related operations"""
    
    @staticmethod
    def get_user_by_email(db: Session, email: str) -> Optional[User]:
        """Get user by email"""
        return db.query(User).filter(User.email == email).first()
    
    @staticmethod
    def get_user_by_id(db: Session, user_id: int) -> Optional[User]:
        """Get user by ID"""
        return db.query(User).filter(User.id == user_id).first()
    
    @staticmethod
    def create_user(db: Session, user_data: UserRegister) -> User:
        """Create new user"""
        db_user = User(
            email=user_data.email,
            password_hash=hash_password(user_data.password),
            first_name=user_data.first_name,
            last_name=user_data.last_name,
        )
        db.add(db_user)
        db.flush()
        
        # Create default free subscription
        subscription = Subscription(
            user_id=db_user.id,
            tier=SubscriptionTier.FREE,
            status="active"
        )
        db.add(subscription)
        db.commit()
        db.refresh(db_user)
        return db_user
    
    @staticmethod
    def update_user(db: Session, user_id: int, user_data: UserUpdate) -> Optional[User]:
        """Update user information"""
        user = UserService.get_user_by_id(db, user_id)
        if not user:
            return None
        
        for key, value in user_data.dict(exclude_unset=True).items():
            setattr(user, key, value)
        
        db.commit()
        db.refresh(user)
        return user
    
    @staticmethod
    def authenticate_user(db: Session, email: str, password: str) -> Optional[User]:
        """Authenticate user with email and password"""
        user = UserService.get_user_by_email(db, email)
        if not user:
            return None
        
        if not verify_password(password, user.password_hash):
            return None
        
        if not user.is_active:
            return None
        
        return user
    
    @staticmethod
    def verify_user(db: Session, user_id: int) -> bool:
        """Mark user as verified"""
        user = UserService.get_user_by_id(db, user_id)
        if not user:
            return False
        
        user.is_verified = True
        db.commit()
        return True
    
    @staticmethod
    def deactivate_user(db: Session, user_id: int) -> bool:
        """Deactivate user account"""
        user = UserService.get_user_by_id(db, user_id)
        if not user:
            return False
        
        user.is_active = False
        db.commit()
        return True
    
    @staticmethod
    def get_user_subscription(db: Session, user_id: int) -> Optional[Subscription]:
        """Get user subscription"""
        return db.query(Subscription).filter(
            Subscription.user_id == user_id
        ).first()
    
    @staticmethod
    def update_subscription_usage(
        db: Session,
        user_id: int,
        searches_used: int = 0,
        indexes_used: int = 0
    ) -> bool:
        """Update subscription usage"""
        subscription = UserService.get_user_subscription(db, user_id)
        if not subscription:
            return False
        
        subscription.monthly_searches_used += searches_used
        subscription.monthly_indexes_used += indexes_used
        db.commit()
        return True
