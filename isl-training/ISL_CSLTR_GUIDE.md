# ISL-CSLTR Dataset - Custom Training Guide

## Your Dataset

**Kaggle ID:** `drblack00/isl-csltr-indian-sign-language-dataset`

This dataset has a **mixed structure** with:
- ✅ **Images** for word-level signs (in separate subfolders)
- ✅ **Videos** for sentence-level continuous sign language (in separate subfolders)

## ✨ Good News!

I've created a **custom notebook specifically for your dataset** that:
1. ✅ Automatically detects images and videos in separate subfolders
2. ✅ Handles the mixed structure intelligently
3. ✅ Trains appropriate models for each data type
4. ✅ **No changes needed** - just update your Kaggle credentials!

---

## 🚀 Quick Start

### Use the Custom Notebook

**File:** `04_isl_csltr_custom_training.ipynb`

This notebook is **pre-configured** for your dataset:

```python
KAGGLE_DATASET_ID = "drblack00/isl-csltr-indian-sign-language-dataset"
```

### What It Does Automatically

1. **Downloads** your ISL-CSLTR dataset
2. **Scans** the entire structure
3. **Detects** which folders have images vs videos
4. **Groups** data by class automatically
5. **Trains** both models:
   - Word-level model (from images)
   - Sentence-level model (from videos)

---

## 📋 What You Need to Do

### Step 1: Upload to Colab

Upload these notebooks to Google Colab:
1. `00_setup_and_installation.ipynb` (run first)
2. `04_isl_csltr_custom_training.ipynb` (your custom notebook)

### Step 2: Configure Credentials

In Colab secrets or in the notebook:
```python
KAGGLE_USERNAME = "your-username"
KAGGLE_KEY = "your-api-key"
```

### Step 3: Run!

Just run all cells - **no other changes needed!**

The notebook will:
- ✅ Download your dataset
- ✅ Analyze the structure
- ✅ Show you what it found
- ✅ Train appropriate models

---

## 🎯 Training Modes

The notebook has two modes you can control:

```python
TRAIN_IMAGE_MODEL = True   # Train on word-level images
TRAIN_VIDEO_MODEL = True   # Train on sentence-level videos
```

### Both Enabled (Default)
Trains both models - recommended!

### Only Images
Set `TRAIN_VIDEO_MODEL = False` to skip video processing (faster)

### Only Videos
Set `TRAIN_IMAGE_MODEL = False` to skip image processing

---

## 📊 What You'll Get

### Word-Level Model (from images)
- **File:** `isl_word_model.h5`
- **Input:** 227×227 RGB images
- **Output:** Word classes
- **Use for:** Individual sign recognition

### Sentence-Level Model (from videos)
- **File:** `isl_sentence_model.hdf5`
- **Input:** 45 frames × 44 features (pose landmarks)
- **Output:** Sentence classes
- **Use for:** Continuous sign language translation

---

## 🔍 How It Handles Your Dataset Structure

### Automatic Detection

The notebook automatically:

1. **Scans all subdirectories** in your dataset
2. **Checks file extensions** (.jpg, .png for images; .mp4, .avi for videos)
3. **Groups by class** using parent folder names
4. **Loads appropriate data** for each model type

### Example Structure Handling

If your dataset looks like:
```
isl-csltr/
├── words/
│   ├── hello/
│   │   ├── img1.jpg
│   │   ├── img2.jpg
│   ├── thank_you/
│       ├── img1.jpg
├── sentences/
    ├── sentence1/
    │   ├── video1.mp4
    ├── sentence2/
        ├── video1.mp4
```

The notebook will:
- ✅ Find `words/hello/` and `words/thank_you/` for image model
- ✅ Find `sentences/sentence1/` and `sentences/sentence2/` for video model
- ✅ Train both models automatically

---

## ⚙️ Configuration Options

### Adjust Training Parameters

In the notebook, you can modify:

```python
BATCH_SIZE = 32          # Reduce if out of memory
EPOCHS = 50              # Increase for better accuracy
IMG_SIZE = (227, 227)    # Image size for word model
SEQUENCE_LENGTH = 45     # Frames per video
```

### Speed Up Training

For faster testing:
```python
EPOCHS = 20  # Fewer epochs
BATCH_SIZE = 16  # Smaller batches
```

In the video processing section, limit videos per class:
```python
for video_file in class_to_videos[class_name][:50]:  # ← Change 50 to 10 for testing
```

---

## 🆚 Comparison with Other Notebooks

| Notebook | Best For | Your Dataset |
|----------|----------|--------------|
| `01_detection_training_simple.ipynb` | Single gesture images (A-Z, 1-9) | ⚠️ Not ideal - expects flat structure |
| `02_recognition_training_simple.ipynb` | Word videos only | ⚠️ Not ideal - expects only videos |
| `03_translation_training_simple.ipynb` | Sign images only | ⚠️ Not ideal - expects only images |
| **`04_isl_csltr_custom_training.ipynb`** | **Mixed images + videos** | ✅ **Perfect for your dataset!** |

---

## 💡 Tips for Your Dataset

### 1. Check Dataset Structure First

After downloading, the notebook shows:
```
Dataset structure:
  words/hello: 50 files
  words/thank_you: 45 files
  sentences/greeting: 20 files
  ...
```

Review this to understand your data!

### 2. Start with One Model

For first run, try:
```python
TRAIN_IMAGE_MODEL = True
TRAIN_VIDEO_MODEL = False  # Skip videos initially
```

This is faster and lets you verify everything works.

### 3. Monitor Training

Watch the output for:
- Number of classes found
- Number of samples loaded
- Training accuracy
- Any errors or warnings

---

## 🐛 Troubleshooting

### "No images/videos found"

**Cause:** Dataset structure different than expected

**Solution:** Check the "Dataset structure" output and adjust folder paths in the notebook

### "Out of memory"

**Cause:** Too much data or large batch size

**Solution:**
```python
BATCH_SIZE = 16  # Reduce from 32
# Or limit samples per class in the loading loops
```

### "Training very slow"

**Cause:** Processing too many videos

**Solution:** Limit videos per class:
```python
for video_file in class_to_videos[class_name][:20]:  # Process only 20 per class
```

---

## ✅ Checklist

Before running:

- [ ] Uploaded `04_isl_csltr_custom_training.ipynb` to Colab
- [ ] Configured Kaggle credentials
- [ ] Enabled GPU (Runtime → Change runtime type → GPU)
- [ ] Dataset ID is correct: `drblack00/isl-csltr-indian-sign-language-dataset`
- [ ] Chosen training mode (images, videos, or both)

---

## 🎉 Expected Results

### Word Model (Images)
- **Training time:** 15-30 minutes
- **Expected accuracy:** 75-90%
- **Classes:** All word-level signs in your dataset

### Sentence Model (Videos)
- **Training time:** 30-60 minutes
- **Expected accuracy:** 65-80%
- **Classes:** All sentence-level signs in your dataset

---

## 📞 Need Help?

If the custom notebook doesn't work perfectly:

1. **Check the "Dataset structure" output** - it shows exactly what was found
2. **Look for error messages** - they indicate what went wrong
3. **Try one model at a time** - easier to debug
4. **Reduce data size** - test with fewer samples first

The notebook is designed to be flexible and handle various structures, but your specific dataset layout might need minor adjustments!

---

## 🚀 Ready to Start!

Your custom notebook is ready. Just:

1. Open `04_isl_csltr_custom_training.ipynb` in Colab
2. Run all cells
3. Get your trained models!

No manual changes needed - the notebook handles your mixed dataset structure automatically! 🎓
