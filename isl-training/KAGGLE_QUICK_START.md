# Kaggle Notebook - Quick Start Card

## 🚀 5-Minute Setup

### 1. Create Notebook
```
https://www.kaggle.com/code → "New Notebook"
```

### 2. Enable GPU
```
Settings (⚙️) → Accelerator → "GPU T4 x2" → Save
```

### 3. Add Dataset
```
"+ Add Data" → Search "isl-csltr" → Add
```

### 4. Change This One Line
```python
# OLD (Colab):
dataset_path_str = kagglehub.dataset_download(KAGGLE_DATASET_ID)
dataset_path = Path(dataset_path_str)

# NEW (Kaggle):
dataset_path = Path('/kaggle/input/isl-csltr-indian-sign-language-dataset')
```

### 5. Remove These Lines
```python
# Remove all Colab-specific code:
from google.colab import userdata  # ← Remove
from google.colab import drive     # ← Remove
drive.mount('/content/drive')      # ← Remove

# Remove Kaggle credential setup:
kaggle_dir = Path.home() / '.kaggle'  # ← Remove entire section
```

### 6. Run!
```
Click "Run All" → Wait 4-5 hours → Download models
```

---

## 📝 Key Differences from Colab

| Aspect | Colab | Kaggle |
|--------|-------|--------|
| Dataset | Download 9GB | Already there! |
| Path | `/root/.cache/kagglehub/...` | `/kaggle/input/...` |
| Credentials | Need to set up | Not needed |
| GPU Limit | 12h with usage caps | 30h/week, no caps |
| Output | Download from Files | Download from Output tab |

---

## ⚡ Fast Training Settings

```python
MAX_IMAGES_PER_CLASS = 100
MAX_VIDEOS_PER_CLASS = 30
IMG_SIZE = (128, 128)
SEQUENCE_LENGTH = 30
BATCH_SIZE = 64
MAX_EPOCHS = 20
PATIENCE = 5
```

**Time: 4-5 hours** ✅

---

## 💾 Download Models

After training:
1. Click **"Output"** tab (right sidebar)
2. Find your `.h5` and `.hdf5` files
3. Click download icon
4. Done!

---

## 🐛 Quick Fixes

**Dataset not found?**
→ Add Data → Search "isl-csltr" → Add

**No GPU?**
→ Settings → GPU T4 x2 → Save

**Out of memory?**
→ Reduce BATCH_SIZE to 32

**Timeout?**
→ Keep browser open, don't sleep computer

---

## ✅ Checklist

- [ ] GPU enabled
- [ ] Dataset added
- [ ] Path changed to `/kaggle/input/...`
- [ ] Colab code removed
- [ ] Fast settings applied
- [ ] Run All clicked

**You're ready!** 🎉

---

## 📊 Expected Results

- **Time:** 4-5 hours
- **Accuracy:** 80-85%
- **GPU usage:** ~5 hours (within 30h/week limit)
- **Models:** 2 files ready to download

---

## 🎯 The Only Line You MUST Change

```python
dataset_path = Path('/kaggle/input/isl-csltr-indian-sign-language-dataset')
```

Everything else is optional optimization!

---

**Full guide:** See `KAGGLE_NOTEBOOK_GUIDE.md`
