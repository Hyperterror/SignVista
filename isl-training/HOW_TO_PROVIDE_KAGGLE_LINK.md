# How to Provide Your Kaggle Dataset Link

## Quick Answer

You provide your Kaggle dataset in **ONE LINE** in the notebook:

```python
KAGGLE_DATASET_ID = "your-username/your-dataset-name"
```

That's it! The notebook handles everything else automatically.

---

## Step-by-Step Guide

### 1. Find Your Dataset ID

Go to your Kaggle dataset page. The URL looks like this:

```
https://www.kaggle.com/datasets/USERNAME/DATASET-NAME
```

Your **Dataset ID** is the part after `/datasets/`:

```
USERNAME/DATASET-NAME
```

### Examples:

| Kaggle URL | Dataset ID |
|------------|------------|
| `https://www.kaggle.com/datasets/prathumarikeri/indian-sign-language-isl` | `prathumarikeri/indian-sign-language-isl` |
| `https://www.kaggle.com/datasets/john/my-isl-data` | `john/my-isl-data` |
| `https://www.kaggle.com/datasets/alice123/sign-language-v2` | `alice123/sign-language-v2` |

### 2. Update the Notebook

Open the training notebook (`01_detection_training_simple.ipynb`) and find this cell:

```python
# ========== CONFIGURATION - UPDATE THESE ==========

# Your Kaggle dataset ID (format: username/dataset-name)
KAGGLE_DATASET_ID = "prathumarikeri/indian-sign-language-isl"  # ← Update this!
```

Replace the dataset ID with yours:

```python
KAGGLE_DATASET_ID = "your-username/your-dataset-name"  # ← Your dataset here!
```

### 3. Run the Notebook

That's it! When you run the notebook, it will:
1. Authenticate with Kaggle using your credentials
2. Download the dataset directly to Colab
3. Start training automatically

---

## Three Ways to Provide Credentials

### Method 1: Colab Secrets (Recommended - Most Secure)

1. In Google Colab, click the **key icon (🔑)** in the left sidebar
2. Add these secrets:

   | Secret Name | Secret Value |
   |-------------|--------------|
   | `KAGGLE_USERNAME` | your-kaggle-username |
   | `KAGGLE_KEY` | your-api-key |
   | `KAGGLE_DATASET_ID` | username/dataset-name |

3. Toggle **"Notebook access"** ON for each
4. The notebook will automatically use these

### Method 2: Direct in Notebook (Quick)

Edit this cell in the notebook:

```python
KAGGLE_USERNAME = "your-username"  # ← Your Kaggle username
KAGGLE_KEY = "your-api-key"        # ← Your Kaggle API key
KAGGLE_DATASET_ID = "username/dataset-name"  # ← Your dataset
```

### Method 3: Upload kaggle.json (Alternative)

1. Download `kaggle.json` from Kaggle (Account → API → Create New Token)
2. In Colab, run:
   ```python
   from google.colab import files
   files.upload()  # Upload kaggle.json
   !mkdir -p ~/.kaggle
   !mv kaggle.json ~/.kaggle/
   !chmod 600 ~/.kaggle/kaggle.json
   ```

---

## Getting Your Kaggle API Key

1. Go to https://www.kaggle.com/
2. Click your profile picture (top right)
3. Click **"Account"**
4. Scroll to **"API"** section
5. Click **"Create New API Token"**
6. This downloads `kaggle.json` containing:
   ```json
   {
     "username": "your-username",
     "key": "abc123def456..."
   }
   ```

---

## Common Issues

### "Dataset not found"
**Problem:** Wrong dataset ID  
**Solution:** Double-check the URL and copy the exact format `username/dataset-name`

### "Access forbidden"
**Problem:** Dataset is private  
**Solution:** Make your dataset public on Kaggle, or ensure you're logged in with the correct account

### "Invalid credentials"
**Problem:** Wrong username or API key  
**Solution:** Re-download `kaggle.json` from Kaggle and use the exact values

---

## Complete Example

Let's say your dataset is at:
```
https://www.kaggle.com/datasets/alice/my-isl-gestures
```

In the notebook, you would write:

```python
KAGGLE_DATASET_ID = "alice/my-isl-gestures"
```

That's all! The notebook will:
- Download from Kaggle ✓
- Extract the files ✓
- Start training ✓

---

## What Happens Behind the Scenes

When you provide the dataset ID, the notebook:

1. **Authenticates** with Kaggle using your credentials
2. **Downloads** the dataset to `/content/data/raw/` in Colab
3. **Unzips** the files automatically
4. **Loads** images/videos from the dataset
5. **Trains** the model using the data

All of this happens in the cloud (Google Colab), not on your computer!

---

## Quick Checklist

Before running the notebook:

- [ ] I have a Kaggle account
- [ ] I have my Kaggle API credentials (username + key)
- [ ] I know my dataset ID (username/dataset-name)
- [ ] I've updated `KAGGLE_DATASET_ID` in the notebook
- [ ] I've configured credentials (secrets or direct)
- [ ] I've enabled GPU in Colab (Runtime → Change runtime type → GPU)

If all checked, you're ready to run! 🚀

---

## Still Confused?

Just remember this ONE line:

```python
KAGGLE_DATASET_ID = "your-username/your-dataset-name"
```

Copy your dataset URL, take the part after `/datasets/`, and paste it there. Done!
