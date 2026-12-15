# ISL Project Organization - Design Document

## 1. Overview

This design document outlines the approach for consolidating three existing ISL (Indian Sign Language) projects into a unified, well-organized structure. The goal is to preserve the best components from each project while creating a maintainable foundation for future development.

## 2. Architecture

### 2.1 High-Level Structure

```
ISL-Unified-Project/
├── detection/              # MediaPipe-based gesture detection
├── recognition/            # LSTM-based word recognition
├── translation/            # Real-time translation with preprocessing
├── shared/                 # Common utilities and helpers
├── models/                 # All trained models
├── config/                 # Configuration files
├── docs/                   # Documentation
├── tests/                  # Unit tests (future)
├── requirements.txt        # Consolidated dependencies
├── README.md              # Main documentation
└── .gitignore             # Git ignore rules
```

### 2.2 Module Responsibilities

#### Detection Module
- **Purpose**: Hand landmark detection using MediaPipe
- **Key Features**: 
  - Real-time hand tracking
  - 42-point landmark extraction
  - Gesture classification using FNN
- **Technology**: MediaPipe, OpenCV, NumPy

#### Recognition Module
- **Purpose**: Word-level ISL recognition from video sequences
- **Key Features**:
  - Video frame processing (45 frames)
  - Pose estimation with MediaPipe PoseNet
  - LSTM-based temporal sequence analysis
  - Web API for video upload
- **Technology**: LSTM, MediaPipe PoseNet, Flask/FastAPI

#### Translation Module
- **Purpose**: Real-time ISL translation with robust preprocessing
- **Key Features**:
  - Face detection activation
  - YOLO-based hand detection
  - Skin segmentation (HSV/YCbCr)
  - SqueezeNet classification
- **Technology**: YOLO-v3, SqueezeNet, OpenCV

## 3. Detailed Design

### 3.1 File Migration Strategy

#### Phase 1: Create Directory Structure
```python
# Directory creation order
directories = [
    'ISL-Unified-Project',
    'ISL-Unified-Project/detection',
    'ISL-Unified-Project/recognition',
    'ISL-Unified-Project/translation',
    'ISL-Unified-Project/shared',
    'ISL-Unified-Project/models',
    'ISL-Unified-Project/models/detection',
    'ISL-Unified-Project/models/recognition',
    'ISL-Unified-Project/models/translation',
    'ISL-Unified-Project/config',
    'ISL-Unified-Project/docs',
]
```

#### Phase 2: Copy Detection Files
**Source**: `Indian-Sign-Language-Detection-main/Indian-Sign-Language-Detection-main/`

| Source File | Destination | Priority |
|------------|-------------|----------|
| isl_detection.py | detection/isl_detection.py | High |
| dataset_keypoint_generation.py | detection/dataset_keypoint_generation.py | High |
| model.h5 | models/detection/gesture_classifier.h5 | High |
| keypoint.csv | detection/data/keypoint.csv | Medium |
| ISL_classifier.ipynb | detection/notebooks/classifier_training.ipynb | Low |
| requirements.txt | (merge) | High |
| README.md | docs/DETECTION.md | Medium |

#### Phase 3: Copy Recognition Files
**Source**: `Indian-Sign-Language-Recognition-pycode/Indian-Sign-Language-Recognition-pycode/`

| Source File | Destination | Priority |
|------------|-------------|----------|
| deploy_code.py | recognition/deploy_code.py | High |
| helper_functions.py | recognition/helper_functions.py | High |
| app.py | recognition/app.py | High |
| run-through-cmd-line.py | recognition/run_cmd.py | Medium |
| lstm-model/170-0.83.hdf5 | models/recognition/lstm_word_model.hdf5 | High |
| train-model.ipynb | recognition/notebooks/lstm_training.ipynb | Low |
| requirements.txt | (merge) | High |
| README.md | docs/RECOGNITION.md | Medium |

#### Phase 4: Copy Translation Files
**Source**: `Indian-Sign-Language-Translator-main/Indian-Sign-Language-Translator-main/App/`

| Source File | Destination | Priority |
|------------|-------------|----------|
| main.py | translation/main.py | High |
| preprocessing.py | translation/preprocessing.py | High |
| yolo.py | translation/yolo.py | High |
| select_final.py | translation/select_final.py | Medium |
| final_model | models/translation/squeezenet_model | High |
| model_class.json | config/translation_classes.json | High |
| yolo_models/cross-hands.cfg | config/yolo/cross-hands.cfg | High |
| README.md | docs/TRANSLATION.md | Medium |

### 3.2 Dependency Consolidation

#### Strategy
1. Extract all dependencies from three requirements.txt files
2. Remove duplicates
3. Resolve version conflicts (use latest compatible version)
4. Organize by category
5. Test compatibility

#### Expected Dependencies Structure
```txt
# Core ML/DL Frameworks
tensorflow>=2.8.0
keras>=2.8.0

# Computer Vision
opencv-python>=4.5.0
mediapipe>=0.8.0

# Deep Learning Models
imageai>=2.1.6

# Data Processing
numpy>=1.21.0
pandas>=1.3.0

# Web Framework (for recognition API)
flask>=2.0.0
# OR
fastapi>=0.70.0
uvicorn>=0.15.0

# Image Processing
Pillow>=8.0.0

# Utilities
python-multipart>=0.0.5
```

### 3.3 Configuration Management

#### config/detection_config.json
```json
{
  "model_path": "../models/detection/gesture_classifier.h5",
  "landmark_count": 42,
  "confidence_threshold": 0.7,
  "camera_index": 0,
  "frame_width": 640,
  "frame_height": 480
}
```

#### config/recognition_config.json
```json
{
  "model_path": "../models/recognition/lstm_word_model.hdf5",
  "frame_count": 45,
  "keypoint_count": 22,
  "supported_words": ["Hello", "How are you", "Thank you"],
  "confidence_threshold": 0.6
}
```

#### config/translation_config.json
```json
{
  "model_path": "../models/translation/squeezenet_model",
  "class_mapping": "../config/translation_classes.json",
  "yolo_config": "../config/yolo/cross-hands.cfg",
  "yolo_weights": "../config/yolo/cross-hands.weights",
  "face_cascade": "haarcascade_frontalface_default.xml",
  "activation_threshold": 5,
  "num_classes": 10
}
```

### 3.4 Path Updates Required

All copied Python files will need path updates:

#### Detection Module
```python
# OLD: model.h5
# NEW: ../models/detection/gesture_classifier.h5

# OLD: keypoint.csv
# NEW: data/keypoint.csv
```

#### Recognition Module
```python
# OLD: lstm-model/170-0.83.hdf5
# NEW: ../models/recognition/lstm_word_model.hdf5
```

#### Translation Module
```python
# OLD: final_model
# NEW: ../models/translation/squeezenet_model

# OLD: model_class.json
# NEW: ../config/translation_classes.json

# OLD: yolo_models/cross-hands.cfg
# NEW: ../config/yolo/cross-hands.cfg
```

### 3.5 Documentation Structure

#### README.md (Main)
```markdown
# ISL Unified Project

## Overview
Comprehensive Indian Sign Language recognition system combining:
- Real-time gesture detection (MediaPipe)
- Word-level recognition (LSTM)
- Translation with preprocessing (YOLO + SqueezeNet)

## Quick Start
[Installation and basic usage]

## Modules
- [Detection](docs/DETECTION.md)
- [Recognition](docs/RECOGNITION.md)
- [Translation](docs/TRANSLATION.md)

## Credits
[Original project attributions]
```

#### docs/DETECTION.md
- Original README content
- Usage examples
- Model details
- API reference

#### docs/RECOGNITION.md
- Original README content
- API endpoints
- Video processing details
- Model architecture

#### docs/TRANSLATION.md
- Original README content
- Pipeline explanation
- Preprocessing steps
- Model details

### 3.6 .gitignore Configuration

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
*.egg-info/

# Models (large files - document download source instead)
*.h5
*.hdf5
*.weights
*.pb
models/*/

# Data
*.csv
data/
datasets/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Jupyter
.ipynb_checkpoints/

# Logs
*.log
logs/
```

## 4. Implementation Approach

### 4.1 Script-Based Migration

Create a Python script to automate the file organization:

```python
# organize_project.py
import os
import shutil
from pathlib import Path

class ProjectOrganizer:
    def __init__(self, source_dirs, target_dir):
        self.source_dirs = source_dirs
        self.target_dir = Path(target_dir)
        
    def create_structure(self):
        """Create directory structure"""
        pass
        
    def copy_detection_files(self):
        """Copy detection module files"""
        pass
        
    def copy_recognition_files(self):
        """Copy recognition module files"""
        pass
        
    def copy_translation_files(self):
        """Copy translation module files"""
        pass
        
    def merge_requirements(self):
        """Consolidate requirements.txt"""
        pass
        
    def create_documentation(self):
        """Generate documentation files"""
        pass
        
    def update_paths(self):
        """Update file paths in Python scripts"""
        pass
```

### 4.2 Manual Verification Steps

1. **Verify file integrity**: Check all files copied successfully
2. **Test imports**: Ensure Python modules can be imported
3. **Validate paths**: Confirm all path references are correct
4. **Check dependencies**: Test requirements.txt installation
5. **Review documentation**: Ensure all docs are accurate

## 5. Testing Strategy

### 5.1 Smoke Tests

```python
# Test 1: Import all modules
from detection import isl_detection
from recognition import deploy_code, helper_functions
from translation import main, preprocessing, yolo

# Test 2: Load configurations
import json
with open('config/detection_config.json') as f:
    detection_config = json.load(f)

# Test 3: Verify model files exist
import os
assert os.path.exists('models/detection/gesture_classifier.h5')
assert os.path.exists('models/recognition/lstm_word_model.hdf5')
```

### 5.2 Integration Tests (Future)

- Test detection module independently
- Test recognition module independently
- Test translation module independently
- Test end-to-end pipeline

## 6. Correctness Properties

### Property 1: File Completeness
**Description**: All essential files from source projects are present in the organized structure.

**Validation**:
```python
def test_file_completeness():
    """Verify all high-priority files are copied"""
    essential_files = [
        'detection/isl_detection.py',
        'recognition/deploy_code.py',
        'translation/main.py',
        'models/detection/gesture_classifier.h5',
        'models/recognition/lstm_word_model.hdf5',
        'requirements.txt',
        'README.md'
    ]
    for file_path in essential_files:
        assert os.path.exists(os.path.join('ISL-Unified-Project', file_path)), \
            f"Missing essential file: {file_path}"
```

### Property 2: No Duplicate Dependencies
**Description**: The consolidated requirements.txt contains no duplicate packages.

**Validation**:
```python
def test_no_duplicate_dependencies():
    """Verify requirements.txt has unique packages"""
    with open('ISL-Unified-Project/requirements.txt') as f:
        packages = [line.split('==')[0].split('>=')[0].strip() 
                   for line in f if line.strip() and not line.startswith('#')]
    assert len(packages) == len(set(packages)), \
        "Duplicate packages found in requirements.txt"
```

### Property 3: Valid Path References
**Description**: All file paths in Python scripts point to existing files or valid relative paths.

**Validation**:
```python
def test_valid_path_references():
    """Verify all hardcoded paths in scripts are valid"""
    # This would require parsing Python files and checking path strings
    # Implementation would use AST parsing to find path references
    pass
```

### Property 4: Documentation Completeness
**Description**: All modules have corresponding documentation files.

**Validation**:
```python
def test_documentation_completeness():
    """Verify all modules have documentation"""
    required_docs = [
        'README.md',
        'docs/DETECTION.md',
        'docs/RECOGNITION.md',
        'docs/TRANSLATION.md'
    ]
    for doc_path in required_docs:
        assert os.path.exists(os.path.join('ISL-Unified-Project', doc_path)), \
            f"Missing documentation: {doc_path}"
```

### Property 5: Configuration Validity
**Description**: All JSON configuration files are valid and contain required keys.

**Validation**:
```python
def test_configuration_validity():
    """Verify all config files are valid JSON with required keys"""
    configs = {
        'config/detection_config.json': ['model_path', 'landmark_count'],
        'config/recognition_config.json': ['model_path', 'frame_count'],
        'config/translation_config.json': ['model_path', 'class_mapping']
    }
    for config_path, required_keys in configs.items():
        with open(os.path.join('ISL-Unified-Project', config_path)) as f:
            config = json.load(f)
            for key in required_keys:
                assert key in config, \
                    f"Missing required key '{key}' in {config_path}"
```

## 7. Risk Mitigation

### Risk 1: Large Model Files
**Mitigation**: 
- Document model download sources
- Add models/ to .gitignore
- Consider using Git LFS or external storage
- Provide download scripts

### Risk 2: Version Conflicts
**Mitigation**:
- Test consolidated requirements in clean virtual environment
- Document known conflicts
- Provide version ranges instead of exact versions
- Create separate requirements files if needed

### Risk 3: Path Breaking Changes
**Mitigation**:
- Use relative paths consistently
- Create path utility module
- Test all imports after organization
- Document path structure clearly

### Risk 4: Missing Dependencies
**Mitigation**:
- Cross-reference all import statements
- Test each module independently
- Document system-level dependencies (e.g., YOLO weights)
- Provide troubleshooting guide

## 8. Future Enhancements

1. **Unified API**: Create single API endpoint that routes to appropriate module
2. **Shared Utilities**: Extract common code into shared/ module
3. **Configuration Management**: Implement config loader utility
4. **Testing Suite**: Add comprehensive unit and integration tests
5. **CI/CD Pipeline**: Automate testing and deployment
6. **Docker Support**: Containerize each module
7. **Model Registry**: Implement model versioning and management

## 9. Success Criteria

- ✅ All essential files organized in new structure
- ✅ Consolidated requirements.txt installs without errors
- ✅ All Python modules can be imported
- ✅ Documentation is complete and accurate
- ✅ Path references are updated and valid
- ✅ All correctness properties pass validation
- ✅ Original project credits preserved

## 10. Timeline Estimate

- **Phase 1** (Directory Structure): 30 minutes
- **Phase 2** (File Migration): 1-2 hours
- **Phase 3** (Path Updates): 1-2 hours
- **Phase 4** (Dependency Consolidation): 1 hour
- **Phase 5** (Documentation): 1-2 hours
- **Phase 6** (Testing & Validation): 1-2 hours

**Total Estimated Time**: 6-10 hours
