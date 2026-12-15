# 🚀 START HERE - ISL Model Training on Google Colab

## What You Have

I've created a complete training system for your ISL models that runs on Google Colab (free GPU!). Your dataset stays in the cloud - nothing downloads to your computer.

## 📁 Files Created

```
isl-training/
├── START_HERE.md                          ← You are here!
├── HOW_TO_PROVIDE_KAGGLE_LINK.md         ← Detailed guide for dataset setup
├── QUICK_START_GUIDE.md                   ← Step-by-step tutorial
├── FAST_TRAINING_GUIDE.md                 ← Train in under 6 hours!
├── NOTEBOOK_COMPARISON.md                 ← Which notebook to use?
├── README.md                              ← Project overview
├── requirements.txt                       ← Python dependencies
│
├── notebooks/                             ← Jupyter notebooks for Colab
│   ├── 00_setup_and_installation.ipynb   ← Run this FIRST
│   ├── 01_detection_training_simple.ipynb ← Gesture detection (A-Z, 1-9)
│   ├── 02_recognition_training_simple.ipynb ← Word recognition (LSTM)
│   ├── 03_translation_training_simple.ipynb ← Sign translation (SqueezeNet)
│   ├── 04_isl_csltr_custom_training.ipynb ← Custom for ISL-CSLTR dataset
│   ├── 05_large_dataset_download.ipynb   ← For large datasets (9GB+)
│   └── 06_fix_dataset_path.ipynb         ← Fix path issues & verify downloads
│
└── src/                                   ← Python modules
    ├── kaggle_client.py                  ← Handles Kaggle downloads
    └── dataset_loader.py                 ← Loads and processes data
```

## ⚡ Quick Start (3 Steps)

### Step 1: Get Your Kaggle Info

You need 3 things:

1. **Kaggle Username** - Your Kaggle account username
2. **Kaggle API Key** - Get from Kaggle.com → Account → API → Create New Token
3. **Dataset ID** - From your dataset URL: `username/dataset-name`

**Example:** If your dataset is at:
```
https://www.kaggle.com/datasets/alice/my-isl-data
```
Your Dataset ID is: `alice/my-isl-data`

### Step 2: Upload to Google Colab

1. Go to https://colab.research.google.com
2. Upload the notebooks you want to use:
   - `00_setup_and_installation.ipynb` (required first)
   - `01_detection_training_simple.ipynb` (for gesture detection)
   - `02_recognition_training_simple.ipynb` (for word recognition)
   - `03_translation_training_simple.ipynb` (for sign translation)

### Step 3: Run the Notebooks

1. **First**, open `00_setup_and_installation.ipynb`
   - Add your Kaggle credentials
   - Run all cells
   
2. **Then**, choose which model to train:

   **For Detection (Gesture A-Z, 1-9):**
   - Open `01_detection_training_simple.ipynb`
   - Update: `KAGGLE_DATASET_ID = "your-username/your-image-dataset"`
   - Run all cells → Get `gesture_classifier.h5`

   **For Recognition (Word-level):**
   - Open `02_recognition_training_simple.ipynb`
   - Update: `KAGGLE_DATASET_ID = "your-username/your-video-dataset"`
   - Run all cells → Get `lstm_word_model.hdf5`

   **For Translation (Real-time signs):**
   - Open `03_translation_training_simple.ipynb`
   - Update: `KAGGLE_DATASET_ID = "your-username/your-sign-dataset"`
   - Run all cells → Get `squeezenet_model/`

## 🎯 What Each Notebook Does

### Detection Notebook (`01_detection_training_simple.ipynb`)
1. ✅ Downloads image dataset from Kaggle
2. ✅ Extracts MediaPipe hand landmarks (21 keypoints)
3. ✅ Trains FNN classifier for A-Z and 1-9 gestures
4. ✅ Saves as `gesture_classifier.h5`
**Time:** 10-30 minutes | **Dataset:** Images of hand gestures

### Recognition Notebook (`02_recognition_training_simple.ipynb`)
1. ✅ Downloads video dataset from Kaggle
2. ✅ Extracts 45 frames per video
3. ✅ Extracts MediaPipe pose landmarks from each frame
4. ✅ Trains bidirectional LSTM for word recognition
5. ✅ Saves as `lstm_word_model.hdf5`
**Time:** 20-60 minutes | **Dataset:** Videos of sign language words

### Translation Notebook (`03_translation_training_simple.ipynb`)
1. ✅ Downloads image dataset from Kaggle
2. ✅ Preprocesses images (resize to 227x227, normalize)
3. ✅ Applies data augmentation
4. ✅ Trains SqueezeNet with transfer learning (ImageNet weights)
5. ✅ Saves as `squeezenet_model/`
**Time:** 15-45 minutes | **Dataset:** Images of sign language signs

## 📊 What You Get

### Detection Model Output:
- `gesture_classifier.h5` - Trained FNN model
- `class_names.json` - List of gesture classes (A-Z, 1-9)
- `model_metadata.json` - Training info and accuracy

### Recognition Model Output:
- `lstm_word_model.hdf5` - Trained LSTM model
- `word_classes.json` - List of word classes
- `recognition_metadata.json` - Training info and accuracy

### Translation Model Output:
- `squeezenet_model/` - Trained model (SavedModel format)
- `squeezenet_model.h5` - Also in .h5 format
- `sign_classes.json` - List of sign classes (10 classes)
- `translation_metadata.json` - Training info with top-1 and top-3 accuracy

## 💡 How to Provide Your Kaggle Dataset

**The Simple Answer:**

In the notebook, find this line:
```python
KAGGLE_DATASET_ID = "prathumarikeri/indian-sign-language-isl"
```

Replace it with your dataset:
```python
KAGGLE_DATASET_ID = "your-username/your-dataset-name"
```

**That's it!** The notebook handles everything else.

For detailed instructions, see: `HOW_TO_PROVIDE_KAGGLE_LINK.md`

## 🔑 Setting Up Kaggle Credentials

### Option A: Colab Secrets (Recommended)

1. In Colab, click the key icon (🔑) in the left sidebar
2. Add secrets:
   - `KAGGLE_USERNAME`: your-username
   - `KAGGLE_KEY`: your-api-key
3. Toggle "Notebook access" ON

### Option B: Direct in Notebook

Edit these lines in the notebook:
```python
KAGGLE_USERNAME = "your-username"
KAGGLE_KEY = "your-api-key"
```

## ⚙️ Enable GPU (Important!)

1. In Colab: **Runtime** → **Change runtime type**
2. Set **Hardware accelerator** to **GPU**
3. Click **Save**

This makes training 10-50x faster!

## 📖 Documentation

- **START_HERE.md** (this file) - Quick overview
- **HOW_TO_PROVIDE_KAGGLE_LINK.md** - Detailed dataset setup guide
- **QUICK_START_GUIDE.md** - Complete step-by-step tutorial
- **README.md** - Full project documentation

## 🎓 Example Workflow

```
1. Get Kaggle credentials
   ↓
2. Upload notebooks to Colab
   ↓
3. Run 00_setup_and_installation.ipynb
   ↓
4. Update KAGGLE_DATASET_ID in 01_detection_training_simple.ipynb
   ↓
5. Run 01_detection_training_simple.ipynb
   ↓
6. Download trained model
   ↓
7. Use in your ISL application!
```

## ✅ Pre-Flight Checklist

Before running training:

- [ ] I have a Kaggle account
- [ ] I have my Kaggle API key
- [ ] I know my dataset ID (username/dataset-name)
- [ ] I've uploaded notebooks to Colab
- [ ] I've enabled GPU in Colab
- [ ] I've updated `KAGGLE_DATASET_ID` in the notebook

## 🆘 Troubleshooting

### "Kaggle credentials not found"
→ Check that you've added credentials in Colab secrets or updated the notebook

### "Dataset not found"
→ Verify your dataset ID is correct (username/dataset-name)

### "No GPU available"
→ Runtime → Change runtime type → GPU

### "Out of memory"
→ Reduce `BATCH_SIZE` in the configuration cell

## 🎉 Success!

When training completes, you'll see:
```
✓ Model saved to gesture_classifier.h5
✓ Class names saved to class_names.json
✓ Metadata saved to model_metadata.json
```

Download these files and integrate them into your ISL application!

## 🚀 Next Steps

After your first successful training:

1. **Test the model** - Try it with new images
2. **Improve accuracy** - Adjust hyperparameters, add more data
3. **Train other models** - Recognition (LSTM) and Translation (SqueezeNet)
4. **Deploy** - Integrate into your ISL application

## 📞 Need Help?

1. Read `HOW_TO_PROVIDE_KAGGLE_LINK.md` for dataset setup
2. Read `QUICK_START_GUIDE.md` for detailed walkthrough
3. Check error messages in notebook output
4. Verify all credentials are correct

## 🎯 Remember

**The key line to update:**
```python
KAGGLE_DATASET_ID = "your-username/your-dataset-name"
```

Everything else is automatic!

---

**Ready to start?** Open `QUICK_START_GUIDE.md` for the full walkthrough, or jump straight to `notebooks/00_setup_and_installation.ipynb` in Google Colab!

Happy Training! 🚀
