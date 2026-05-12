#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Face embedding service using InsightFace / ArcFace
"""

import numpy as np
import cv2
from typing import List, Optional, Tuple
import logging
import os

try:
    import insightface
except ImportError:
    insightface = None

logger = logging.getLogger(__name__)


class EmbeddingGenerator:
    """Face embedding generation using InsightFace"""
    
    EMBEDDING_DIM = 512  # ArcFace embedding dimension
    
    def __init__(self, model_name: str = "buffalo_l", gpu: bool = True):
        """
        Initialize embedding generator
        
        Args:
            model_name: InsightFace model to use
            gpu: Use GPU acceleration
        """
        self.model_name = model_name
        self.gpu = gpu
        self.model = None
        
        if insightface is None:
            logger.warning("InsightFace not available. Install with: pip install insightface")
            return
        
        try:
            # Set model storage directory
            os.environ['INSIGHTFACE_DATA_DIR'] = '/tmp/insightface'
            
            # Initialize app
            self.model = insightface.app.FaceAnalysis(
                name=model_name,
                providers=['CUDAExecutionProvider' if gpu else 'CPUExecutionProvider']
            )
            self.model.prepare(ctx_id=0 if gpu else -1)
            logger.info(f"Loaded InsightFace model: {model_name}")
        
        except Exception as e:
            logger.error(f"Failed to initialize InsightFace: {e}")
            self.model = None
    
    def generate(self, image_path: str, face_bbox: Optional[Tuple[int, int, int, int]] = None) -> Optional[np.ndarray]:
        """
        Generate embedding for a face
        
        Args:
            image_path: Path to image
            face_bbox: Optional bounding box to crop face region
        
        Returns:
            Face embedding (512-dimensional vector)
        """
        if self.model is None:
            logger.error("Model not initialized")
            return None
        
        try:
            # Read image
            image = cv2.imread(image_path)
            if image is None:
                logger.error(f"Could not read image: {image_path}")
                return None
            
            # Convert BGR to RGB
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # Generate embeddings
            faces = self.model.get(rgb_image)
            
            if not faces:
                logger.warning(f"No faces detected in {image_path}")
                return None
            
            # Return embedding of first (largest) face
            embedding = faces[0].embedding
            
            # Normalize embedding
            embedding = embedding / np.linalg.norm(embedding)
            
            return embedding
        
        except Exception as e:
            logger.error(f"Error generating embedding: {e}", exc_info=True)
            return None
    
    def generate_batch(self, image_paths: List[str]) -> List[Optional[np.ndarray]]:
        """
        Generate embeddings for multiple images
        
        Args:
            image_paths: List of image file paths
        
        Returns:
            List of embeddings
        """
        embeddings = []
        for image_path in image_paths:
            embedding = self.generate(image_path)
            embeddings.append(embedding)
        
        return embeddings
    
    def generate_from_array(self, image: np.ndarray) -> Optional[np.ndarray]:
        """
        Generate embedding from numpy array
        
        Args:
            image: Image as numpy array (BGR format)
        
        Returns:
            Face embedding
        """
        if self.model is None:
            logger.error("Model not initialized")
            return None
        
        try:
            # Convert BGR to RGB
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # Generate embeddings
            faces = self.model.get(rgb_image)
            
            if not faces:
                return None
            
            # Return embedding of first face
            embedding = faces[0].embedding
            embedding = embedding / np.linalg.norm(embedding)
            
            return embedding
        
        except Exception as e:
            logger.error(f"Error generating embedding: {e}")
            return None


# Similarity scoring functions

def cosine_similarity(embedding1: np.ndarray, embedding2: np.ndarray) -> float:
    """
    Calculate cosine similarity between two embeddings
    
    Args:
        embedding1: First embedding
        embedding2: Second embedding
    
    Returns:
        Similarity score (0-1)
    """
    if embedding1 is None or embedding2 is None:
        return 0.0
    
    # Embeddings should already be normalized, but ensure they are
    norm1 = np.linalg.norm(embedding1)
    norm2 = np.linalg.norm(embedding2)
    
    if norm1 == 0 or norm2 == 0:
        return 0.0
    
    embedding1_normalized = embedding1 / norm1
    embedding2_normalized = embedding2 / norm2
    
    similarity = np.dot(embedding1_normalized, embedding2_normalized)
    # Cosine similarity returns value in [-1, 1], we want [0, 1]
    return float((similarity + 1) / 2)


def euclidean_distance(embedding1: np.ndarray, embedding2: np.ndarray) -> float:
    """
    Calculate Euclidean distance between two embeddings
    
    Args:
        embedding1: First embedding
        embedding2: Second embedding
    
    Returns:
        Distance score
    """
    if embedding1 is None or embedding2 is None:
        return float('inf')
    
    return float(np.linalg.norm(embedding1 - embedding2))


# Singleton instance
_generator_instance: Optional[EmbeddingGenerator] = None


def get_embedding_generator(model_name: str = "buffalo_l") -> EmbeddingGenerator:
    """Get singleton embedding generator instance"""
    global _generator_instance
    
    if _generator_instance is None:
        _generator_instance = EmbeddingGenerator(model_name=model_name)
    
    return _generator_instance
