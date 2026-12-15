# ISL ML Model Training

Google Colab-based training infrastructure for Indian Sign Language (ISL) recognition models.

## Overview

This project provides Jupyter notebooks and Python modules for training three types of ISL recognition models:

1. **Detection Model** (FNN) - Gesture classification for A-Z and 1-9
2. **Recognition Model** (LSTM) - Word-level sign language recognition
3. **Translation Model** (SqueezeNet) - Real-time sign translation

All training is designed to run on Google Colab with free GPU access and direct Kaggle dataset integration.

## Quick Start

### 1. Open in Google Colab

Upload the notebooks to Google Colab or open them directly from Google Drive.

### 2. Run Setup Notebook

Start with `notebooks/00_setup_and_installation.ipynb` to:
- Install dependencies
- Configure Kaggle API credentials
- Set up directory structure
- Verify GPU availability

### 3. Configure Your Dataset

You'll need:
- **Kaggle Username**: Your Kaggle account username
- **Kaggle API Key**: From your Kaggle account settings
- **Dataset ID**: Format `username/dataset-name` from your Kaggle dataset URL

### 4. Choose a Training Notebook

- `01_detection_training.ipynb` - Train gesture detection model
- `02_recognition_training.ipynb` - Train word recognition model
- `03_translation_training.ipynb` - Train translation model

## Project Structure

```
isl-training/
├── notebooks/              # Jupyter notebooks for Google Colab
│   ├── 00_setup_and_installation.ipynb
│   ├── 01_detection_training.ipynb
│   ├── 02_recognition_training.ipynb
│   ├── 03_translation_training.ipynb
│   ├── 04_hyperparameter_tuning.ipynb
│   ├── 05_edge_optimization.ipynb
│   └── 06_testing_and_demo.ipynb
├── src/                    # Python modules
│   ├── kaggle_client.py
│   ├── dataset_loader.py
│   ├── preprocessing.py
│   ├── augmentation.py
│   ├── trainers/
│   │   ├── detection_trainer.py
│   │   ├── recognition_trainer.py
│   │   └── translation_trainer.py
│   ├── evaluation.py
│   ├── export_pipeline.py
│   ├── version_manager.py
│   └── training_monitor.py
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## How to Provide Kaggle Dataset

### Method 1: Colab Secrets (Recommended)

1. In Google Colab, click the key icon (🔑) in the left sidebar
2. Add secrets:
   - `KAGGLE_USERNAME`: your-username
   - `KAGGLE_KEY`: your-api-key
   - `KAGGLE_DATASET_ID`: username/dataset-name
3. Toggle "Notebook access" on for each secret

### Method 2: Direct in Notebook

Edit the configuration cell in each notebook:

```python
KAGGLE_DATASET_ID = "your-username/your-dataset-name"
```

### Finding Your Dataset ID

From your Kaggle dataset URL:
```
https://www.kaggle.com/datasets/USERNAME/DATASET-NAME
                                 ^^^^^^^^  ^^^^^^^^^^^^
                                    |           |
                                    +-----+-----+
                                          |
                                    Dataset ID
```

Example: `prathumarikeri/indian-sign-language-isl`

## Models Produced

Each training notebook produces:

### Detection Model
- **File**: `gesture_classifier.h5`
- **Input**: 63 features (MediaPipe hand landmarks)
- **Output**: 35 classes (A-Z, 1-9)
- **Format**: Keras .h5

### Recognition Model
- **File**: `lstm_word_model.hdf5`
- **Input**: (45, 44) - 45 frames × 44 features
- **Output**: Word classes
- **Format**: Keras .hdf5

### Translation Model
- **Directory**: `squeezenet_model/`
- **Input**: (227, 227, 3) - RGB images
- **Output**: 10 sign classes
- **Format**: TensorFlow SavedModel

## Features

- ✅ Direct Kaggle dataset integration
- ✅ Automatic GPU/CPU detection
- ✅ Real-time training progress monitoring
- ✅ Comprehensive evaluation metrics
- ✅ Model versioning and experiment tracking
- ✅ Google Drive integration for model storage
- ✅ Edge device optimization (TFLite)
- ✅ Hyperparameter tuning
- ✅ Transfer learning support

## Requirements

- Google Colab account (free tier works)
- Kaggle account with API credentials
- Kaggle dataset with ISL images/videos

## Tips for Google Colab

1. **Enable GPU**: Runtime > Change runtime type > Hardware accelerator > GPU
2. **Save to Drive**: Mount Google Drive to save models permanently
3. **Session Limits**: Free Colab has usage limits - save frequently
4. **Reconnect**: If disconnected, re-run setup notebook

## Troubleshooting

### "Kaggle API credentials not found"
- Check that kaggle.json is properly configured
- Verify credentials in Colab secrets or notebook

### "No GPU available"
- Go to Runtime > Change runtime type
- Set Hardware accelerator to GPU
- Note: GPU availability depends on Colab usage

### "Dataset download failed"
- Verify dataset ID is correct
- Check Kaggle API credentials
- Ensure dataset is public or you have access

### "Out of memory"
- Reduce batch size in training configuration
- Use smaller model architecture
- Clear runtime and restart

## Support

For issues or questions:
1. Check the setup notebook for configuration help
2. Review error messages in notebook outputs
3. Verify Kaggle credentials and dataset access

## License

See individual model documentation for license information.
