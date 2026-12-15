# Quick Start Guide - ISL Model Training on Google Colab

## 🎯 What You Need

1. **Kaggle Account** - Sign up at https://kaggle.com
2. **Kaggle API Credentials** - Get from your Kaggle account settings
3. **Your Dataset** - ISL dataset uploaded to Kaggle
4. **Google Colab** - Free account at https://colab.research.google.com

## 📋 Step-by-Step Setup

### Step 1: Get Your Kaggle API Credentials

1. Go to https://www.kaggle.com/
2. Click your profile picture (top right) → **Account**
3. Scroll to **API** section
4. Click **"Create New API Token"**
5. This downloads `kaggle.json` - open it to see your credentials:
   ```json
   {
     "username": "your-username",
     "key": "abc123def456..."
   }
   ```

### Step 2: Find Your Dataset ID

1. Go to your Kaggle dataset page
2. Look at the URL:
   ```
   https://www.kaggle.com/datasets/USERNAME/DATASET-NAME
   ```
3. Your Dataset ID is: `USERNAME/DATASET-NAME`

**Example:**
- URL: `https://www.kaggle.com/datasets/prathumarikeri/indian-sign-language-isl`
- Dataset ID: `prathumarikeri/indian-sign-language-isl`

### Step 3: Upload to Google Colab

1. Go to https://colab.research.google.com
2. Click **File** → **Upload notebook**
3. Upload `00_setup_and_installation.ipynb` from the `notebooks/` folder
4. Also upload the `src/` folder to Colab

### Step 4: Configure Credentials in Colab

**Option A: Using Colab Secrets (Recommended - More Secure)**

1. In Colab, click the **key icon (🔑)** in the left sidebar
2. Click **"Add new secret"**
3. Add three secrets:

   | Name | Value |
   |------|-------|
   | `KAGGLE_USERNAME` | your-kaggle-username |
   | `KAGGLE_KEY` | your-api-key-from-kaggle.json |
   | `KAGGLE_DATASET_ID` | username/dataset-name |

4. Toggle **"Notebook access"** ON for each secret

**Option B: Direct in Notebook (Quick but Less Secure)**

Edit the configuration cells in the notebook:

```python
KAGGLE_USERNAME = "your-username"
KAGGLE_KEY = "your-api-key"
KAGGLE_DATASET_ID = "username/dataset-name"
```

### Step 5: Enable GPU

1. In Colab, go to **Runtime** → **Change runtime type**
2. Set **Hardware accelerator** to **GPU**
3. Click **Save**

### Step 6: Run the Setup Notebook

1. Open `00_setup_and_installation.ipynb`
2. Click **Runtime** → **Run all**
3. Wait for all cells to complete
4. You should see ✓ checkmarks for each step

## 🚀 Training Your First Model

### For Detection Model (Gesture Classification A-Z, 1-9)

1. Open `01_detection_training.ipynb` in Colab
2. Make sure your dataset contains gesture images
3. Run all cells
4. Model will be saved as `gesture_classifier.h5`

### For Recognition Model (Word Recognition)

1. Open `02_recognition_training.ipynb` in Colab
2. Make sure your dataset contains video files
3. Run all cells
4. Model will be saved as `lstm_word_model.hdf5`

### For Translation Model (Sign Translation)

1. Open `03_translation_training.ipynb` in Colab
2. Make sure your dataset contains sign images
3. Run all cells
4. Model will be saved in `squeezenet_model/` directory

## 📊 What Happens During Training

1. **Dataset Download** - Kaggle dataset downloads directly to Colab (not your computer!)
2. **Preprocessing** - Images/videos are processed using MediaPipe
3. **Training** - Model trains using GPU (much faster than CPU)
4. **Evaluation** - Performance metrics and confusion matrix generated
5. **Export** - Trained model saved in compatible format
6. **Google Drive** - Model automatically saved to your Drive (if mounted)

## 💾 Where Are My Models?

Models are saved in two places:

1. **Colab Session** (temporary):
   - `/content/models/detection/gesture_classifier.h5`
   - `/content/models/recognition/lstm_word_model.hdf5`
   - `/content/models/translation/squeezenet_model/`

2. **Google Drive** (permanent):
   - `/content/drive/MyDrive/ISL_Models/detection/`
   - `/content/drive/MyDrive/ISL_Models/recognition/`
   - `/content/drive/MyDrive/ISL_Models/translation/`

## ⚠️ Important Notes

### Dataset Size
- **Large datasets** (>5GB) may take 10-30 minutes to download
- **Progress bar** will show download status
- Dataset is **cached** - won't re-download in same session

### GPU Limits
- Free Colab has **usage limits** (typically 12 hours per day)
- If you run out, wait or upgrade to Colab Pro
- **Save frequently** to Google Drive!

### Session Disconnects
- If Colab disconnects, you'll lose unsaved work
- **Mount Google Drive** to save models permanently
- Re-run setup notebook after reconnecting

## 🔧 Troubleshooting

### "Kaggle API credentials not found"
**Solution:** Check that you've added secrets correctly or updated the notebook cells

### "Dataset not found"
**Solution:** Verify your dataset ID is correct and the dataset is public

### "No GPU available"
**Solution:** 
1. Runtime → Change runtime type → GPU
2. If still no GPU, you may have hit usage limits

### "Out of memory"
**Solution:** 
1. Reduce batch size in training config
2. Use smaller images
3. Restart runtime and try again

### "Download timed out" or "Path does not exist"
**Solution:** 
1. **Quick fix:** Use `06_fix_dataset_path.ipynb` - finds actual path and verifies download
2. For 9GB datasets: Use `05_large_dataset_download.ipynb` (downloads to Google Drive)
3. See `PATH_FIX_GUIDE.md` for detailed instructions

## 📞 Need Help?

1. Check error messages in notebook output
2. Verify all credentials are correct
3. Ensure dataset is accessible on Kaggle
4. Try running setup notebook again

## 🎉 Success Checklist

- [ ] Kaggle credentials configured
- [ ] Dataset ID updated
- [ ] GPU enabled in Colab
- [ ] Setup notebook runs without errors
- [ ] Google Drive mounted
- [ ] Training notebook runs successfully
- [ ] Model saved to Google Drive

## Next Steps

Once training completes:
1. Download your trained model from Google Drive
2. Test it using the demo notebook
3. Integrate it into your ISL application
4. Try hyperparameter tuning for better accuracy

Happy Training! 🚀
