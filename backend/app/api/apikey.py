#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
API Key management endpoints
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas import APIKeyCreate, APIKeyCreateResponse, APIKeyResponse
from app.services import APIKeyService
from app.api.auth import extract_token_from_request
from app.core.security import extract_user_id_from_token

router = APIRouter(prefix="/api/apikey", tags=["API Keys"])


@router.post("/create", response_model=APIKeyCreateResponse)
async def create_api_key(
    request_data: APIKeyCreate,
    request=Depends(lambda request: request),
    db: Session = Depends(get_db)
):
    """
    Create a new API key for the authenticated user
    """
    # Extract token and user ID
    token = extract_token_from_request(request)
    user_id = extract_user_id_from_token(token)
    
    # Generate and store API key
    plain_key, db_key = APIKeyService.create_api_key(
        db=db,
        user_id=user_id,
        name=request_data.name,
        description=request_data.description,
        rate_limit=request_data.rate_limit or 100,
    )
    
    # Return response with plain key (only shown on creation)
    return APIKeyCreateResponse(
        id=db_key.id,
        name=db_key.name,
        description=db_key.description,
        is_active=db_key.is_active,
        rate_limit=db_key.rate_limit,
        last_used_at=db_key.last_used_at,
        created_at=db_key.created_at,
        expires_at=db_key.expires_at,
        key=plain_key,
    )


@router.get("/list", response_model=list[APIKeyResponse])
async def list_api_keys(
    request=Depends(lambda request: request),
    db: Session = Depends(get_db)
):
    """
    List all API keys for the authenticated user
    """
    # Extract token and user ID
    token = extract_token_from_request(request)
    user_id = extract_user_id_from_token(token)
    
    # Get user's API keys
    keys = APIKeyService.get_user_api_keys(db, user_id)
    return keys


@router.delete("/{key_id}")
async def delete_api_key(
    key_id: int,
    request=Depends(lambda request: request),
    db: Session = Depends(get_db)
):
    """
    Delete an API key
    """
    # Extract token and user ID
    token = extract_token_from_request(request)
    user_id = extract_user_id_from_token(token)
    
    # Verify key belongs to user
    from app.models import APIKey
    key = db.query(APIKey).filter(APIKey.id == key_id).first()
    
    if not key:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="API key not found"
        )
    
    if key.user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this key"
        )
    
    # Delete key
    APIKeyService.delete_api_key(db, key_id)
    
    return {"message": "API key deleted successfully"}
