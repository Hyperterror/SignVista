# Complete Guide: Using Kaggle Notebooks for ISL Training

## 🎯 Why Kaggle is Perfect for You

1. ✅ **Dataset already on Kaggle** - No 9GB download needed!
2. ✅ **Free GPU** - 30 hours/week (enough for your 4-5 hour training)
3. ✅ **No Colab limits** - You won't hit usage caps
4. ✅ **Same interface** - Similar to Colab
5. ✅ **Faster setup** - Dataset is pre-loaded

---

## 🚀 Step-by-Step Setup (5 Minutes)

### Step 1: Create Kaggle Account (If Needed)

1. Go to https://www.kaggle.com/
2. Click "Register" (top right)
3. Sign up with Google/Email
4. Verify your email

### Step 2: Create New Notebook

1. Go to https://www.kaggle.com/code
2. Click **"New Notebook"** button (top right)
3. A new notebook opens automatically

### Step 3: Enable GPU

1. Look at the right sidebar
2. Click **"⚙️ Settings"** (or scroll down to "Session Options")
3. Under **"Accelerator"**, select **"GPU T4 x2"**
4. Click **"Save"**

You should see "GPU T4 x2" indicator at the top!

### Step 4: Add the ISL Dataset

1. On the right sidebar, click **"+ Add Data"**
2. In the search box, type: **"isl-csltr-indian-sign-language-dataset"**
3. Find the dataset by **drblack00**
4. Click **"Add"** next to it
5. The dataset will appear under "Input" section

**Dataset path will be:**
```
/kaggle/input/isl-csltr-indian-sign-language-dataset/
```

### Step 5: Upload Your Notebook

**Option A: Copy-Paste (Easiest)**
1. Open your notebook file (04 or 07) in a text editor
2. Copy all the code
3. In Kaggle, click "+ Code" to add cells
4. Paste your code

**Option B: Upload File**
1. Click "File" → "Upload Notebook"
2. Select your `.ipynb` file
3. Wait for upload

### Step 6: Modify Dataset Path

**Find this code in your notebook:**
```python
import kagglehub
dataset_path_str = kagglehub.dataset_download(KAGGLE_DATASET_ID)
dataset_path = Path(dataset_path_str)
```

**Replace with:**
```python
from pathlib import Path

# Dataset is already available in Kaggle!
dataset_path = Path('/kaggle/input/isl-csltr-indian-sign-language-dataset')

print(f"✓ Dataset available at: {dataset_path}")
print(f"  Exists: {dataset_path.exists()}")

# Verify contents
if dataset_path.exists():
    print("\nDataset contents:")
    items = list(dataset_path.iterdir())
    for item in items[:10]:
        print(f"  {item.name}")
    if len(items) > 10:
        print(f"  ... and {len(items) - 10} more items")
```

### Step 7: Remove Colab-Specific Code

**Remove these lines (if present):**
```python
from google.colab import userdata
from google.colab import drive
drive.mount('/content/drive')
```

**Remove Kaggle credential setup:**
```python
# Remove this entire section - not needed in Kaggle!
kaggle_dir = Path.home() / '.kaggle'
kaggle_dir.mkdir(exist_ok=True)
# ... etc
```

### Step 8: Run Your Notebook!

1. Click **"Run All"** at the top
2. Or run cells one by one with Shift+Enter
3. Monitor progress in the output

**Expected time:** 4-5 hours with fast training settings

---

## 📝 Complete Modified Notebook for Kaggle

Here's what your notebook should look like for Kaggle:

### Cell 1: Configuration
```python
# ========== FAST TRAINING CONFIGURATION ==========

# SPEED OPTIMIZATIONS
MAX_IMAGES_PER_CLASS = 100      # Limit images per class
MAX_VIDEOS_PER_CLASS = 30       # Limit videos per class
IMG_SIZE = (128, 128)           # Smaller images
SEQUENCE_LENGTH = 30            # Shorter sequences
BATCH_SIZE = 64                 # Larger batches
MAX_EPOCHS = 20                 # Fewer epochs
PATIENCE = 5                    # Early stopping patience

# QUALITY SETTINGS
USE_AUGMENTATION = True         # Data augmentation
USE_TRANSFER_LEARNING = True    # Pre-trained weights

print("✓ Fast training configuration loaded")
print(f"  Max images per class: {MAX_IMAGES_PER_CLASS}")
print(f"  Max videos per class: {MAX_VIDEOS_PER_CLASS}")
print(f"  Image size: {IMG_SIZE}")
print(f"  Batch size: {BATCH_SIZE}")
```

### Cell 2: Install Dependencies
```python
# Most packages are pre-installed in Kaggle
# Only install if needed
!pip install -q mediapipe

print("✓ Dependencies ready")
```

### Cell 3: Setup Dataset Path
```python
import os
import numpy as np
from pathlib import Path

# Dataset is already available in Kaggle!
dataset_path = Path('/kaggle/input/isl-csltr-indian-sign-language-dataset')

print(f"✓ Dataset available at: {dataset_path}")
print(f"  Exists: {dataset_path.exists()}")

# Verify contents
if dataset_path.exists():
    print("\nDataset contents:")
    items = list(dataset_path.iterdir())
    for item in items[:10]:
        print(f"  {item.name}")
    if len(items) > 10:
        print(f"  ... and {len(items) - 10} more items")
else:
    print("❌ ERROR: Dataset not found!")
    print("   Make sure you added the dataset using '+ Add Data'")
```

### Cell 4: Analyze Dataset
```python
print(f"Analyzing dataset structure...\n")

image_extensions = {'.jpg', '.jpeg', '.png', '.bmp'}
video_extensions = {'.mp4', '.avi', '.mov', '.mkv'}

# Quick scan
image_folders = set()
video_folders = set()

for root, dirs, files in os.walk(dataset_path):
    root_path = Path(root)
    for file in files:
        ext = Path(file).suffix.lower()
        if ext in image_extensions:
            image_folders.add(root_path)
        elif ext in video_extensions:
            video_folders.add(root_path)

image_folders = sorted(list(image_folders))
video_folders = sorted(list(video_folders))

print(f"✓ Found {len(image_folders)} folders with images")
print(f"✓ Found {len(video_folders)} folders with videos")
```

### Cell 5-10: Rest of Your Training Code

Keep the rest of your training code the same, with the optimizations from `HOW_TO_MAKE_NOTEBOOK_FAST.md`

---

## 💾 Saving Your Models

### Option 1: Download Directly

After training completes:
```python
# Models are saved in the working directory
# Download them from Kaggle's output section
print("Models saved:")
print("  - isl_word_model_fast.h5")
print("  - isl_sentence_model_fast.hdf5")
```

Then click the "Output" tab on the right and download the files.

### Option 2: Save to Kaggle Datasets

```python
# Create a dataset from your output
# This makes models reusable in other notebooks

import shutil

# Create output directory
output_dir = Path('/kaggle/working/models')
output_dir.mkdir(exist_ok=True)

# Copy models
shutil.copy('isl_word_model_fast.h5', output_dir)
shutil.copy('isl_sentence_model_fast.hdf5', output_dir)

print("✓ Models saved to /kaggle/working/models/")
print("  Click 'Save Version' to create a dataset")
```

Then click **"Save Version"** → **"Save & Run All"** to create a dataset with your models.

---

## 🔧 Kaggle-Specific Tips

### 1. Session Time Limit

- Kaggle gives you **12 hours per session**
- You have **30 hours per week** total
- Your training takes 4-5 hours, so you're fine!

### 2. Internet Access

- Kaggle notebooks have internet access
- But you don't need it - dataset is already there!

### 3. GPU Quota

- Free tier: 30 GPU hours/week
- Resets every week
- Check usage: Profile → Settings → GPU Quota

### 4. Saving Work

- Click **"Save Version"** regularly
- Creates checkpoints you can return to
- Auto-saves every few minutes

### 5. Viewing Output

- Click **"Output"** tab on right to see generated files
- Download models from there after training

---

## 🐛 Troubleshooting

### "Dataset not found"

**Solution:**
1. Make sure you clicked "+ Add Data"
2. Search for "isl-csltr-indian-sign-language-dataset"
3. Click "Add" next to the dataset
4. Verify path: `/kaggle/input/isl-csltr-indian-sign-language-dataset`

### "GPU not available"

**Solution:**
1. Click Settings (⚙️) on right
2. Under "Accelerator", select "GPU T4 x2"
3. Click "Save"
4. Restart kernel if needed

### "Out of memory"

**Solution:**
1. Reduce `BATCH_SIZE` to 32
2. Reduce `MAX_IMAGES_PER_CLASS` to 50
3. Reduce `IMG_SIZE` to (96, 96)
4. Restart kernel and try again

### "Session timeout"

**Solution:**
- Keep the browser tab open
- Don't let computer sleep
- If it times out, just restart from where it stopped

---

## ⏱️ Expected Timeline

### With Fast Training Settings:

```
Step 1-3: Setup                    5 minutes
Step 4: Dataset analysis           2 minutes
Step 5: Image loading             20-30 minutes
Step 6: Video loading             15-20 minutes
Step 7: Image model training      1-1.5 hours
Step 8: Video model training      2-2.5 hours
─────────────────────────────────────────────
Total:                            4-5 hours ✅
```

### GPU Quota Usage:
- Training: ~5 hours
- Testing/debugging: ~1 hour
- **Total: ~6 hours** (well within 30 hours/week limit)

---

## ✅ Quick Checklist

Before you start:
- [ ] Kaggle account created
- [ ] New notebook created
- [ ] GPU enabled (GPU T4 x2)
- [ ] Dataset added (isl-csltr-indian-sign-language-dataset)
- [ ] Code copied/uploaded
- [ ] Dataset path changed to `/kaggle/input/...`
- [ ] Colab-specific code removed
- [ ] Fast training settings applied

Then:
- [ ] Click "Run All"
- [ ] Wait 4-5 hours
- [ ] Download models from Output tab
- [ ] Done! 🎉

---

## 🎯 Summary

**What you're doing:**
1. Using Kaggle Notebooks (free GPU)
2. Dataset already there (no download!)
3. Fast training (4-5 hours)
4. Download models when done

**Key changes from Colab:**
1. Dataset path: `/kaggle/input/isl-csltr-indian-sign-language-dataset`
2. Remove Colab-specific code
3. Remove Kaggle credential setup (not needed)
4. Everything else stays the same!

**You'll have trained models in 4-5 hours!** 🚀

---

## 📞 Need Help?

If you get stuck:
1. Check the "Troubleshooting" section above
2. Verify GPU is enabled
3. Verify dataset is added
4. Check the path is correct
5. Restart kernel and try again

**You're all set! Start training!** 💪
