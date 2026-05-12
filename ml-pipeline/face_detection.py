#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Face detection service using RetinaFace
"""

import numpy as np
import cv2
from typing import List, Tuple, Optional
import logging
from pathlib import Path

try:
    from retinaface import RetinaFace
except ImportError:
    RetinaFace = None

logger = logging.getLogger(__name__)


class Face:
    """Detected face information"""
    
    def __init__(self, bbox: Tuple[float, float, float, float], confidence: float):
        """
        Initialize face detection result
        
        Args:
            bbox: Bounding box (x, y, w, h)
            confidence: Detection confidence score
        """
        self.x, self.y, self.width, self.height = bbox
        self.confidence = confidence
        self.embedding: Optional[np.ndarray] = None


class FaceDetector:
    """Face detection using RetinaFace"""
    
    def __init__(self, confidence_threshold: float = 0.5, gpu: bool = True):
        """
        Initialize face detector
        
        Args:
            confidence_threshold: Minimum confidence for detection
            gpu: Use GPU acceleration
        """
        self.confidence_threshold = confidence_threshold
        self.gpu = gpu
        
        if RetinaFace is None:
            logger.warning("RetinaFace not available. Install with: pip install retinaface")
            self.detector = None
        else:
            try:
                # RetinaFace model will be auto-downloaded on first use
                self.detector = RetinaFace
            except Exception as e:
                logger.error(f"Failed to initialize RetinaFace: {e}")
                self.detector = None
    
    def detect(self, image_path: str) -> List[Face]:
        """
        Detect faces in image
        
        Args:
            image_path: Path to image file
        
        Returns:
            List of detected faces
        """
        if self.detector is None:
            logger.error("Detector not initialized")
            return []
        
        try:
            # Read image
            if isinstance(image_path, str):
                image = cv2.imread(image_path)
            else:
                image = image_path
            
            if image is None:
                logger.error(f"Could not read image: {image_path}")
                return []
            
            # Convert BGR to RGB for RetinaFace
            rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            
            # Detect faces
            faces_dict = self.detector.detect_faces(rgb_image)
            
            faces = []
            if faces_dict:
                for face_data in faces_dict:
                    bbox = face_data['facial_area']
                    confidence = face_data['score']
                    
                    if confidence >= self.confidence_threshold:
                        # Convert bbox format (x1, y1, x2, y2) -> (x, y, w, h)
                        x1, y1, x2, y2 = bbox
                        x = x1
                        y = y1
                        w = x2 - x1
                        h = y2 - y1
                        
                        face = Face((x, y, w, h), confidence)
                        faces.append(face)
            
            logger.info(f"Detected {len(faces)} faces in image")
            return faces
        
        except Exception as e:
            logger.error(f"Error detecting faces: {e}", exc_info=True)
            return []
    
    def detect_batch(self, image_paths: List[str]) -> List[List[Face]]:
        """
        Detect faces in multiple images
        
        Args:
            image_paths: List of image file paths
        
        Returns:
            List of detected faces for each image
        """
        results = []
        for image_path in image_paths:
            faces = self.detect(image_path)
            results.append(faces)
        
        return results
    
    def crop_face(self, image_path: str, face: Face, padding: float = 0.1) -> Optional[np.ndarray]:
        """
        Crop face region from image
        
        Args:
            image_path: Path to image
            face: Face object with bounding box
            padding: Padding ratio around face
        
        Returns:
            Cropped face image
        """
        try:
            image = cv2.imread(image_path)
            if image is None:
                return None
            
            height, width = image.shape[:2]
            
            # Add padding
            pad_x = int(face.width * padding)
            pad_y = int(face.height * padding)
            
            x1 = max(0, int(face.x - pad_x))
            y1 = max(0, int(face.y - pad_y))
            x2 = min(width, int(face.x + face.width + pad_x))
            y2 = min(height, int(face.y + face.height + pad_y))
            
            cropped = image[y1:y2, x1:x2]
            return cropped
        
        except Exception as e:
            logger.error(f"Error cropping face: {e}")
            return None


# Singleton instance
_detector_instance: Optional[FaceDetector] = None


def get_face_detector(confidence_threshold: float = 0.5) -> FaceDetector:
    """Get singleton face detector instance"""
    global _detector_instance
    
    if _detector_instance is None:
        _detector_instance = FaceDetector(confidence_threshold=confidence_threshold)
    
    return _detector_instance
