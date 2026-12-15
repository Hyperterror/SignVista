# ISL Project Organization - Requirements

## Overview
Organize and consolidate important files from three existing ISL (Indian Sign Language) repositories into a unified project structure for building a comprehensive ISL recognition and translation system.

## User Stories

### US-1: Project Structure Organization
**As a** developer  
**I want to** organize files from three different ISL projects into a single coherent structure  
**So that** I can build upon existing work efficiently and avoid duplication

**Acceptance Criteria:**
- AC-1.1: A new project folder is created with a clear directory structure
- AC-1.2: Essential files from all three source projects are identified and copied
- AC-1.3: Duplicate or redundant files are excluded
- AC-1.4: A README documenting the file organization is created

### US-2: Detection Module Files
**As a** developer  
**I want to** extract key detection files from the Detection project  
**So that** I can use MediaPipe-based hand landmark detection

**Acceptance Criteria:**
- AC-2.1: Core detection scripts (isl_detection.py, dataset_keypoint_generation.py) are copied
- AC-2.2: Pre-trained model (model.h5) is included
- AC-2.3: Keypoint data (keypoint.csv) is preserved
- AC-2.4: Requirements file is copied for dependency tracking

### US-3: Recognition Module Files
**As a** developer  
**I want to** extract key recognition files from the Recognition project  
**So that** I can implement word-level ISL recognition using LSTM

**Acceptance Criteria:**
- AC-3.1: Core recognition scripts (deploy_code.py, helper_functions.py) are copied
- AC-3.2: LSTM model weights (170-0.83.hdf5) are included
- AC-3.3: Web app file (app.py) is preserved for deployment
- AC-3.4: Training notebook is included for reference

### US-4: Translation Module Files
**As a** developer  
**I want to** extract key translation files from the Translator project  
**So that** I can implement real-time ISL translation with background independence

**Acceptance Criteria:**
- AC-4.1: Main application file (main.py) is copied
- AC-4.2: Preprocessing scripts (preprocessing.py, yolo.py) are included
- AC-4.3: Model files (final_model, model_class.json) are preserved
- AC-4.4: YOLO configuration files are included

### US-5: Unified Dependencies
**As a** developer  
**I want to** consolidate all requirements from three projects  
**So that** I have a single requirements file for the unified project

**Acceptance Criteria:**
- AC-5.1: All unique dependencies from three requirements.txt files are merged
- AC-5.2: Version conflicts are resolved
- AC-5.3: A single consolidated requirements.txt is created
- AC-5.4: Dependencies are organized by module/purpose

### US-6: Documentation Consolidation
**As a** developer  
**I want to** create comprehensive documentation for the organized project  
**So that** team members understand the project structure and capabilities

**Acceptance Criteria:**
- AC-6.1: A master README is created explaining the project structure
- AC-6.2: Each module's capabilities are documented
- AC-6.3: Original project credits are preserved
- AC-6.4: Setup and usage instructions are provided

## File Organization Structure

```
ISL-Unified-Project/
├── detection/
│   ├── isl_detection.py
│   ├── dataset_keypoint_generation.py
│   ├── model.h5
│   ├── keypoint.csv
│   └── ISL_classifier.ipynb
├── recognition/
│   ├── deploy_code.py
│   ├── helper_functions.py
│   ├── app.py
│   ├── train-model.ipynb
│   └── models/
│       └── 170-0.83.hdf5
├── translation/
│   ├── main.py
│   ├── preprocessing.py
│   ├── yolo.py
│   ├── select_final.py
│   ├── final_model
│   ├── model_class.json
│   └── yolo_models/
│       └── cross-hands.cfg
├── shared/
│   └── (common utilities if any)
├── docs/
│   ├── README.md
│   ├── DETECTION.md
│   ├── RECOGNITION.md
│   └── TRANSLATION.md
├── requirements.txt
└── .gitignore
```

## Technical Considerations

### Dependencies to Consolidate
- Python 3.6+
- MediaPipe
- OpenCV (opencv-python)
- TensorFlow/Keras
- NumPy
- Pillow
- ImageAI
- LSTM model dependencies

### Files to Exclude
- Duplicate README files (consolidate into one)
- Training data folders (too large, document source instead)
- Redundant notebooks
- Build artifacts
- IDE-specific files

## Priority
**High** - This is foundational work needed before implementing new features

## Estimated Effort
**Medium** - Requires careful analysis and organization but no new code development

## Dependencies
- Access to all three source folders
- Understanding of each project's architecture
- PRD requirements for the final system

## Notes
- Preserve original project credits and licenses
- Document the source of each file for traceability
- Consider creating symbolic links for large model files if needed
- Ensure all paths are updated in copied scripts
