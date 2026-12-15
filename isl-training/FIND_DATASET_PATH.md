# How to Find Your Dataset Path

## The Problem

`kagglehub` downloads to a different location than the regular Kaggle CLI. You need to find where it actually downloaded the files.

---

## ✅ Solution: Find the Actual Path

### Step 1: Run This Code to Find the Dataset

```python
import kagglehub

# Download and get the actual path
path = kagglehub.dataset_download("drblack00/isl-csltr-indian-sign-language-dataset")

print("=" * 60)
print("Dataset downloaded to:")
print(path)
print("=" * 60)

# Verify it exists
import os
if os.path.exists(path):
    print("\n✓ Path exists!")
    print("\nContents:")
    for item in os.listdir(path)[:20]:  # Show first 20 items
        print(f"  - {item}")
else:
    print("\n✗ Path does not exist!")
```

### Step 2: Copy the Path

The output will show something like:
```
Dataset downloaded to:
/root/.cache/kagglehub/datasets/drblack00/isl-csltr-indian-sign-language-dataset/versions/1
```

**Copy this exact path!**

### Step 3: Use This Path in Training

In your training notebook, use the path from Step 1:

```python
from pathlib import Path

# Use the ACTUAL path from kagglehub
dataset_path = Path("/root/.cache/kagglehub/datasets/drblack00/isl-csltr-indian-sign-language-dataset/versions/1")

print(f"Using dataset at: {dataset_path}")
print(f"Exists: {dataset_path.exists()}")

# List contents
if dataset_path.exists():
    print("\nDataset contents:")
    for item in dataset_path.iterdir():
        print(f"  {item.name}")
```

---

## 🔍 Alternative: Search for the Dataset

If you're not sure where it downloaded, search for it:

```python
import os
from pathlib import Path

# Common locations where kagglehub downloads
search_paths = [
    "/root/.cache/kagglehub",
    "/root/.kaggle",
    "/content",
    str(Path.home() / ".cache/kagglehub"),
]

print("Searching for dataset...\n")

for search_path in search_paths:
    if os.path.exists(search_path):
        print(f"Checking: {search_path}")
        
        # Search for ISL dataset
        for root, dirs, files in os.walk(search_path):
            if "isl-csltr" in root.lower():
                print(f"  ✓ FOUND: {root}")
                
                # Show contents
                try:
                    contents = os.listdir(root)
                    print(f"    Files: {len(contents)}")
                    print(f"    Sample: {contents[:5]}")
                except:
                    pass
```

---

## 📂 About Google Drive Path

### Your Drive Link:
```
https://drive.google.com/drive/u/0/folders/12wdSdyZhjohClOu31cdajo1sRMJztKWo
```

### To Use Files from This Drive Folder:

1. **Mount Google Drive:**
```python
from google.colab import drive
drive.mount('/content/drive')
```

2. **Find the folder name:**
   - Go to that Drive link
   - Look at the folder name (probably "ISL_Data" or similar)

3. **Use the path:**
```python
from pathlib import Path

# Replace 'FolderName' with actual folder name from Drive
dataset_path = Path('/content/drive/MyDrive/FolderName')

print(f"Checking: {dataset_path}")
print(f"Exists: {dataset_path.exists()}")

if dataset_path.exists():
    print("\nContents:")
    for item in dataset_path.iterdir():
        print(f"  {item.name}")
```

---

## 🎯 Quick Fix: Use kagglehub Path Directly

**Simplest solution:**

```python
import kagglehub
from pathlib import Path

# Let kagglehub download and tell us where it put the files
dataset_path_str = kagglehub.dataset_download("drblack00/isl-csltr-indian-sign-language-dataset")
dataset_path = Path(dataset_path_str)

print(f"✓ Dataset at: {dataset_path}")

# Now use this path for everything
print(f"\nVerifying...")
print(f"  Exists: {dataset_path.exists()}")
print(f"  Is directory: {dataset_path.is_dir()}")

if dataset_path.exists():
    files = list(dataset_path.iterdir())
    print(f"  Files/folders: {len(files)}")
    print(f"\nFirst 10 items:")
    for item in files[:10]:
        print(f"    {item.name}")
```

---

## 🐛 Common Issues

### Issue 1: "Path does not exist"

**Cause:** Using wrong path

**Solution:** Run the code above to find actual path

### Issue 2: "Permission denied"

**Cause:** Trying to access Drive without mounting

**Solution:**
```python
from google.colab import drive
drive.mount('/content/drive')
```

### Issue 3: "Empty folder"

**Cause:** Download didn't complete or files in subfolder

**Solution:** Check subfolders:
```python
import os
for root, dirs, files in os.walk(dataset_path):
    print(f"{root}: {len(files)} files")
```

---

## ✅ Complete Working Example

```python
# Step 1: Download with kagglehub
import kagglehub
from pathlib import Path

print("Downloading dataset...")
dataset_path_str = kagglehub.dataset_download("drblack00/isl-csltr-indian-sign-language-dataset")
dataset_path = Path(dataset_path_str)

print(f"\n✓ Downloaded to: {dataset_path}")

# Step 2: Verify
print(f"\nVerifying dataset...")
if not dataset_path.exists():
    print("✗ ERROR: Path does not exist!")
    print("Searching for dataset...")
    
    # Search
    import os
    for root, dirs, files in os.walk("/root/.cache/kagglehub"):
        if "isl-csltr" in root.lower() and files:
            print(f"Found at: {root}")
            dataset_path = Path(root)
            break

# Step 3: Explore structure
print(f"\nDataset structure:")
all_items = list(dataset_path.rglob("*"))
print(f"  Total items: {len(all_items)}")

images = [f for f in all_items if f.suffix.lower() in {'.jpg', '.png', '.jpeg'}]
videos = [f for f in all_items if f.suffix.lower() in {'.mp4', '.avi', '.mov'}]

print(f"  Images: {len(images)}")
print(f"  Videos: {len(videos)}")

# Step 4: Show folder structure
print(f"\nFolder structure:")
folders = [d for d in dataset_path.rglob("*") if d.is_dir()]
for folder in folders[:20]:
    rel_path = folder.relative_to(dataset_path)
    file_count = len(list(folder.iterdir()))
    print(f"  {rel_path}: {file_count} items")

print(f"\n✓ Dataset ready at: {dataset_path}")
```

---

## 🎯 Summary

**Problem:** Path `/content/drive/MyDrive/ISL_Data/ISL_CSLTR_Corpus` doesn't exist

**Why:** `kagglehub` downloads to a different location (usually `/root/.cache/kagglehub/...`)

**Solution:** 
1. Run `kagglehub.dataset_download()` and capture the returned path
2. Use that exact path in your training code
3. Don't assume the path - let kagglehub tell you where it put the files

**Quick fix:**
```python
import kagglehub
path = kagglehub.dataset_download("drblack00/isl-csltr-indian-sign-language-dataset")
# Use 'path' variable directly - it's the correct location!
```
