#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Celery tasks for async processing
"""

from celery import Celery, shared_task
from sqlalchemy.orm import Session
from datetime import datetime, timezone
import logging

from app.core.config import settings
from app.core.database import SessionLocal
from app.models import Image, Face
from app.core.constants import IndexingStatus

logger = logging.getLogger(__name__)

# Initialize Celery
celery_app = Celery(
    'facesearch',
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND
)

celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
    task_time_limit=settings.CELERY_TASK_TIME_LIMIT,
    task_soft_time_limit=settings.CELERY_TASK_SOFT_TIME_LIMIT,
)


@shared_task(bind=True, max_retries=3)
def process_image_task(self, image_id: int):
    """
    Task to process image: detect faces and generate embeddings
    
    Args:
        image_id: ID of image to process
    """
    db = SessionLocal()
    
    try:
        # Get image
        image = db.query(Image).filter(Image.id == image_id).first()
        if not image:
            logger.error(f"Image {image_id} not found")
            return
        
        # Update status
        image.processing_status = IndexingStatus.PROCESSING
        db.commit()
        
        logger.info(f"Processing image {image_id}")
        
        # TODO: Implement face detection
        # 1. Download image from S3
        # 2. Run face detection (RetinaFace)
        # 3. Generate embeddings for each face (InsightFace)
        # 4. Store face records in database
        # 5. Store embeddings in Qdrant
        
        # Mark as completed
        image.processing_status = IndexingStatus.COMPLETED
        image.processed_at = datetime.now(timezone.utc)
        db.commit()
        
        logger.info(f"Completed processing image {image_id}")
        
    except Exception as exc:
        logger.error(f"Error processing image {image_id}: {exc}", exc_info=True)
        
        # Update image status
        image = db.query(Image).filter(Image.id == image_id).first()
        if image:
            image.processing_status = IndexingStatus.FAILED
            image.processing_error = str(exc)
            db.commit()
        
        # Retry with exponential backoff
        raise self.retry(exc=exc, countdown=2 ** self.request.retries)
    
    finally:
        db.close()


@shared_task
def cleanup_old_searches(days: int = 30):
    """
    Task to clean up old search queries
    
    Args:
        days: Delete searches older than this many days
    """
    from app.models import SearchQuery
    
    db = SessionLocal()
    
    try:
        cutoff_date = datetime.now(timezone.utc) - timedelta(days=days)
        count = db.query(SearchQuery).filter(
            SearchQuery.created_at < cutoff_date
        ).delete()
        db.commit()
        
        logger.info(f"Deleted {count} old search queries")
    
    except Exception as e:
        logger.error(f"Error in cleanup task: {e}", exc_info=True)
        db.rollback()
    
    finally:
        db.close()


@shared_task
def reset_monthly_quotas():
    """
    Task to reset monthly usage quotas
    Runs on first day of month
    """
    from app.models import Subscription
    
    db = SessionLocal()
    
    try:
        # Reset monthly counters
        db.query(Subscription).update({
            Subscription.monthly_searches_used: 0,
            Subscription.monthly_indexes_used: 0,
        })
        db.commit()
        
        logger.info("Reset monthly quotas for all users")
    
    except Exception as e:
        logger.error(f"Error resetting quotas: {e}", exc_info=True)
        db.rollback()
    
    finally:
        db.close()
