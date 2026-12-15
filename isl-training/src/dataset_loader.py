"""
Dataset Loader for ISL Model Training

Handles loading, validation, and splitting of image and video datasets.
"""

import os
import cv2
import numpy as np
from pathlib import Path
from typing import Tuple, List, Dict, Optional
from dataclasses import dataclass
from sklearn.model_selection import train_test_split
from collections import Counter
import json


@dataclass
class DataSplit:
    """Container for train/val/test data splits"""
    train_data: np.ndarray
    train_labels: np.ndarray
    val_data: np.ndarray
    val_labels: np.ndarray
    test_data: np.ndarray
    test_labels: np.ndarray
    class_names: List[str]
    
    def summary(self) -> str:
        """Generate summary of data split"""
        return f"""
Dataset Split Summary:
- Training samples: {len(self.train_data)}
- Validation samples: {len(self.val_data)}
- Test samples: {len(self.test_data)}
- Total samples: {len(self.train_data) + len(self.val_data) + len(self.test_data)}
- Number of classes: {len(self.class_names)}
- Classes: {', '.join(self.class_names)}
"""


class DatasetLoader:
    """
    Loads and prepares datasets for training.
    
    Supports both image and video datasets with automatic file type detection.
    """
    
    def __init__(self, cache_dir: str = 'data/cache'):
        """
        Initialize dataset loader.
        
        Args:
            cache_dir: Directory for caching processed data
        """
        self.cache_dir = Path(cache_dir)
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        
        # Supported file extensions
        self.image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff'}
        self.video_extensions = {'.mp4', '.avi', '.mov', '.mkv'}
    
    def load_images(
        self, 
        dataset_path: str, 
        classes: Optional[List[str]] = None,
        img_size: Optional[Tuple[int, int]] = None
    ) -> Tuple[np.ndarray, np.ndarray, List[str]]:
        """
        Load image dataset from directory structure.
        
        Expected structure:
        dataset_path/
            class1/
                image1.jpg
                image2.jpg
            class2/
                image1.jpg
                image2.jpg
        
        Args:
            dataset_path: Path to dataset root directory
            classes: Optional list of class names to load (loads all if None)
            img_size: Optional tuple (height, width) to resize images
            
        Returns:
            Tuple of (images, labels, class_names)
            - images: np.ndarray of shape (n_samples, height, width, channels)
            - labels: np.ndarray of shape (n_samples,) with class indices
            - class_names: List of class names
        """
        path = Path(dataset_path)
        
        if not path.exists():
            raise FileNotFoundError(f"Dataset path not found: {dataset_path}")
        
        # Get class directories
        class_dirs = [d for d in path.iterdir() if d.is_dir()]
        
        if not class_dirs:
            raise ValueError(f"No class directories found in {dataset_path}")
        
        # Filter classes if specified
        if classes:
            class_dirs = [d for d in class_dirs if d.name in classes]
            if not class_dirs:
                raise ValueError(f"None of the specified classes found: {classes}")
        
        # Sort for consistent ordering
        class_dirs = sorted(class_dirs, key=lambda x: x.name)
        class_names = [d.name for d in class_dirs]
        
        print(f"Loading images from {len(class_names)} classes...")
        
        images = []
        labels = []
        
        for class_idx, class_dir in enumerate(class_dirs):
            class_name = class_dir.name
            
            # Get all image files in this class
            image_files = [
                f for f in class_dir.iterdir() 
                if f.suffix.lower() in self.image_extensions
            ]
            
            print(f"  {class_name}: {len(image_files)} images")
            
            for img_file in image_files:
                try:
                    # Read image
                    img = cv2.imread(str(img_file))
                    
                    if img is None:
                        print(f"    Warning: Could not read {img_file.name}")
                        continue
                    
                    # Convert BGR to RGB
                    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
                    
                    # Resize if specified
                    if img_size:
                        img = cv2.resize(img, (img_size[1], img_size[0]))
                    
                    images.append(img)
                    labels.append(class_idx)
                    
                except Exception as e:
                    print(f"    Error loading {img_file.name}: {e}")
                    continue
        
        if not images:
            raise ValueError("No images were successfully loaded")
        
        # Convert to numpy arrays
        images = np.array(images)
        labels = np.array(labels)
        
        print(f"\n✓ Loaded {len(images)} images")
        print(f"  Image shape: {images.shape}")
        print(f"  Label shape: {labels.shape}")
        
        return images, labels, class_names
    
    def load_videos(
        self, 
        dataset_path: str, 
        sequence_length: int = 45,
        classes: Optional[List[str]] = None
    ) -> Tuple[List[np.ndarray], np.ndarray, List[str]]:
        """
        Load video dataset from directory structure.
        
        Expected structure:
        dataset_path/
            class1/
                video1.mp4
                video2.mp4
            class2/
                video1.mp4
                video2.mp4
        
        Args:
            dataset_path: Path to dataset root directory
            sequence_length: Number of frames to extract per video
            classes: Optional list of class names to load
            
        Returns:
            Tuple of (video_sequences, labels, class_names)
            - video_sequences: List of np.ndarray, each of shape (sequence_length, height, width, channels)
            - labels: np.ndarray of shape (n_samples,) with class indices
            - class_names: List of class names
        """
        path = Path(dataset_path)
        
        if not path.exists():
            raise FileNotFoundError(f"Dataset path not found: {dataset_path}")
        
        # Get class directories
        class_dirs = [d for d in path.iterdir() if d.is_dir()]
        
        if not class_dirs:
            raise ValueError(f"No class directories found in {dataset_path}")
        
        # Filter classes if specified
        if classes:
            class_dirs = [d for d in class_dirs if d.name in classes]
        
        class_dirs = sorted(class_dirs, key=lambda x: x.name)
        class_names = [d.name for d in class_dirs]
        
        print(f"Loading videos from {len(class_names)} classes...")
        
        video_sequences = []
        labels = []
        
        for class_idx, class_dir in enumerate(class_dirs):
            class_name = class_dir.name
            
            # Get all video files in this class
            video_files = [
                f for f in class_dir.iterdir() 
                if f.suffix.lower() in self.video_extensions
            ]
            
            print(f"  {class_name}: {len(video_files)} videos")
            
            for video_file in video_files:
                try:
                    frames = self._extract_frames(str(video_file), sequence_length)
                    
                    if frames is not None:
                        video_sequences.append(frames)
                        labels.append(class_idx)
                    else:
                        print(f"    Warning: Could not extract frames from {video_file.name}")
                        
                except Exception as e:
                    print(f"    Error loading {video_file.name}: {e}")
                    continue
        
        if not video_sequences:
            raise ValueError("No videos were successfully loaded")
        
        labels = np.array(labels)
        
        print(f"\n✓ Loaded {len(video_sequences)} video sequences")
        print(f"  Sequence shape: {video_sequences[0].shape}")
        print(f"  Label shape: {labels.shape}")
        
        return video_sequences, labels, class_names
    
    def _extract_frames(
        self, 
        video_path: str, 
        num_frames: int
    ) -> Optional[np.ndarray]:
        """
        Extract evenly spaced frames from a video.
        
        Args:
            video_path: Path to video file
            num_frames: Number of frames to extract
            
        Returns:
            np.ndarray of shape (num_frames, height, width, channels) or None if failed
        """
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            return None
        
        # Get total frame count
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        
        if total_frames == 0:
            cap.release()
            return None
        
        # Calculate frame indices to extract
        if total_frames >= num_frames:
            # Evenly sample frames
            indices = np.linspace(0, total_frames - 1, num_frames, dtype=int)
        else:
            # If video has fewer frames, we'll pad later
            indices = list(range(total_frames))
        
        frames = []
        
        for idx in indices:
            cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
            ret, frame = cap.read()
            
            if ret:
                # Convert BGR to RGB
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                frames.append(frame)
        
        cap.release()
        
        if not frames:
            return None
        
        # Pad with zeros if needed
        while len(frames) < num_frames:
            frames.append(np.zeros_like(frames[0]))
        
        return np.array(frames)
    
    def detect_file_type(self, file_path: str) -> str:
        """
        Detect if file is image or video.
        
        Args:
            file_path: Path to file
            
        Returns:
            'image', 'video', or 'unknown'
        """
        ext = Path(file_path).suffix.lower()
        
        if ext in self.image_extensions:
            return 'image'
        elif ext in self.video_extensions:
            return 'video'
        else:
            return 'unknown'
    
    def validate_dataset(
        self, 
        data: np.ndarray, 
        labels: np.ndarray, 
        min_samples_per_class: int = 10
    ) -> Tuple[bool, str]:
        """
        Validate dataset has sufficient samples per class.
        
        Args:
            data: Dataset samples
            labels: Dataset labels
            min_samples_per_class: Minimum required samples per class
            
        Returns:
            Tuple of (is_valid, message)
        """
        if len(data) == 0:
            return False, "Dataset is empty"
        
        if len(data) != len(labels):
            return False, f"Data and labels length mismatch: {len(data)} vs {len(labels)}"
        
        # Count samples per class
        class_counts = Counter(labels)
        
        # Check minimum samples
        insufficient_classes = [
            (cls, count) for cls, count in class_counts.items() 
            if count < min_samples_per_class
        ]
        
        if insufficient_classes:
            msg = f"Insufficient samples in {len(insufficient_classes)} class(es):\n"
            for cls, count in insufficient_classes:
                msg += f"  Class {cls}: {count} samples (minimum: {min_samples_per_class})\n"
            return False, msg
        
        # All checks passed
        msg = f"Dataset validated: {len(data)} samples across {len(class_counts)} classes\n"
        msg += "Samples per class:\n"
        for cls, count in sorted(class_counts.items()):
            msg += f"  Class {cls}: {count} samples\n"
        
        return True, msg
    
    def split_data(
        self,
        data: np.ndarray,
        labels: np.ndarray,
        class_names: List[str],
        train_ratio: float = 0.7,
        val_ratio: float = 0.15,
        test_ratio: float = 0.15,
        random_state: int = 42
    ) -> DataSplit:
        """
        Split data into train/val/test sets with stratification.
        
        Args:
            data: Dataset samples
            labels: Dataset labels
            class_names: List of class names
            train_ratio: Proportion for training set
            val_ratio: Proportion for validation set
            test_ratio: Proportion for test set
            random_state: Random seed for reproducibility
            
        Returns:
            DataSplit object containing all splits
        """
        # Validate ratios
        total_ratio = train_ratio + val_ratio + test_ratio
        if not np.isclose(total_ratio, 1.0):
            raise ValueError(f"Ratios must sum to 1.0, got {total_ratio}")
        
        # First split: separate test set
        train_val_data, test_data, train_val_labels, test_labels = train_test_split(
            data, labels,
            test_size=test_ratio,
            stratify=labels,
            random_state=random_state
        )
        
        # Second split: separate train and validation
        val_size_adjusted = val_ratio / (train_ratio + val_ratio)
        train_data, val_data, train_labels, val_labels = train_test_split(
            train_val_data, train_val_labels,
            test_size=val_size_adjusted,
            stratify=train_val_labels,
            random_state=random_state
        )
        
        split = DataSplit(
            train_data=train_data,
            train_labels=train_labels,
            val_data=val_data,
            val_labels=val_labels,
            test_data=test_data,
            test_labels=test_labels,
            class_names=class_names
        )
        
        print(split.summary())
        
        return split
    
    def save_split_to_cache(self, split: DataSplit, cache_name: str) -> None:
        """
        Save data split to cache for reuse.
        
        Args:
            split: DataSplit object to save
            cache_name: Name for cached split
        """
        cache_path = self.cache_dir / f"{cache_name}.npz"
        
        np.savez_compressed(
            cache_path,
            train_data=split.train_data,
            train_labels=split.train_labels,
            val_data=split.val_data,
            val_labels=split.val_labels,
            test_data=split.test_data,
            test_labels=split.test_labels,
            class_names=split.class_names
        )
        
        print(f"✓ Saved split to cache: {cache_path}")
    
    def load_split_from_cache(self, cache_name: str) -> Optional[DataSplit]:
        """
        Load data split from cache.
        
        Args:
            cache_name: Name of cached split
            
        Returns:
            DataSplit object or None if not found
        """
        cache_path = self.cache_dir / f"{cache_name}.npz"
        
        if not cache_path.exists():
            return None
        
        try:
            data = np.load(cache_path, allow_pickle=True)
            
            split = DataSplit(
                train_data=data['train_data'],
                train_labels=data['train_labels'],
                val_data=data['val_data'],
                val_labels=data['val_labels'],
                test_data=data['test_data'],
                test_labels=data['test_labels'],
                class_names=list(data['class_names'])
            )
            
            print(f"✓ Loaded split from cache: {cache_path}")
            return split
            
        except Exception as e:
            print(f"Warning: Could not load cache {cache_name}: {e}")
            return None
