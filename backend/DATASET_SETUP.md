# Dataset Setup Guide

## Option 1: Accept Dataset Terms (Recommended)

Visit these URLs and click "Download" to accept terms, then run the script again:

1. https://www.kaggle.com/datasets/kent0n-li/chatdoctor-200k
2. https://www.kaggle.com/datasets/russellyates88/medical-questions-and-answers
3. https://www.kaggle.com/datasets/lavita/medical-qa-datasets

After accepting terms, run: `python scripts/download_dataset.py`

## Option 2: Manual Download

1. **Download dataset manually from Kaggle:**
   - Go to any of the above URLs
   - Click "Download" button
   - Extract the ZIP file
   - Place CSV files in `backend/data/raw/`

2. **Process the dataset:**
   ```bash
   python scripts/process_manual_dataset.py
   ```

## Option 3: Use Sample Data (Quick Start)

Generate sample medical dialogue data for testing:

```bash
python scripts/create_sample_data.py
```

This creates a small dataset to test the system without Kaggle.

## Option 4: Use Alternative Public Datasets

These datasets often don't require acceptance:
- Search "medical qa" on Kaggle and look for datasets with unrestricted access
- Use HuggingFace datasets (example in scripts/download_from_huggingface.py)

## Troubleshooting

If you keep getting 403 errors after accepting terms:
1. Wait a few minutes after accepting on Kaggle
2. Try regenerating your Kaggle API token
3. Make sure you're logged into the same account
