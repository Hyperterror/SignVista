import json
from pathlib import Path

notebook_path = r"d:\College\Programming\Sign Language\isl-training\notebooks\04_isl_csltr_custom_training.ipynb"

with open(notebook_path, 'r', encoding='utf-8') as f:
    try:
        nb = json.load(f)
    except json.JSONDecodeError as e:
        print(f"File is corrupted: {e}. Attempting manual repair of Step 4...")
        f.seek(0)
        content = f.read()
        # The common error is the triple quotes or extra quotes in Step 4
        # We'll try to fix the obvious syntax error if it's currently invalid JSON
        fixed_content = content.replace('"## Step 4', '## Step 4')
        fixed_content = fixed_content.replace('this step.""', 'this step."')
        # This is a bit risky if there are many errors.
        # Let's try to just load it after some string replacements if it failed.
        try:
            nb = json.loads(fixed_content)
        except:
            print("Manual repair failed. Using a backup or reconstruction would be better.")
            raise e

# 1. Fix the markdown cell for Step 4
for cell in nb.get('cells', []):
    if cell.get('cell_type') == 'markdown':
        source = cell.get('source', [])
        if isinstance(source, list) and len(source) > 0:
            if 'Step 4:' in source[0]:
                cell['source'] = [
                    "## Step 4: Download ISL-CSLTR Dataset\n",
                    "\n",
                    "**Note:** If you have a slow connection or the 9GB download times out, use `05_large_dataset_download.ipynb` first, then skip this step."
                ]

# 2. Fix the code cell for Option 2 (Data Path)
for cell in nb.get('cells', []):
    if cell.get('cell_type') == 'code':
        source = cell.get('source', [])
        if any("OPTION 2: Use Pre-Downloaded Dataset" in line for line in source):
            cell['source'] = [
                "# ========== OPTION 2: Use Pre-Downloaded Dataset ==========\n",
                "# Checking for dataset in Google Drive first (from 05_large_dataset_download.ipynb)\n",
                "from pathlib import Path\n",
                "\n",
                "drive_path = Path('/content/drive/MyDrive/ISL_Data')\n",
                "local_path = Path('data/raw')\n",
                "\n",
                "if drive_path.exists():\n",
                "    dataset_path = drive_path\n",
                "    print(\"✓ Found dataset in Google Drive\")\n",
                "else:\n",
                "    dataset_path = local_path\n",
                "    print(\"⚠ Dataset not found in Google Drive, using local path: data/raw\")\n",
                "\n",
                "print(f\"Using dataset at: {dataset_path}\")\n",
                "print(\"\\nDataset contents:\")\n",
                "!ls -lh {dataset_path}"
            ]

# 3. Ensure subsequent cells use the 'dataset_path' variable
for cell in nb.get('cells', []):
    if cell.get('cell_type') == 'code':
        source = cell.get('source', [])
        if any("dataset_path = Path('data/raw')" in line for line in source) and not any("OPTION 2" in line for line in source):
            new_source = []
            for line in source:
                if "dataset_path = Path('data/raw')" in line:
                    new_source.append("    if 'dataset_path' not in locals():\n")
                    new_source.append("        dataset_path = Path('data/raw')\n")
                else:
                    new_source.append(line)
            cell['source'] = new_source

with open(notebook_path, 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1)

print("✓ Notebook fixed and updated!")
