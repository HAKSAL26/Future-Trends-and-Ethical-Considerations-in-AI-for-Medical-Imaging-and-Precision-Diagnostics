"""
Test script to verify Kaggle authentication
"""
import os
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.config import settings

print("=" * 60)
print("Kaggle Credentials Check")
print("=" * 60)
print()
print(f"KAGGLE_USERNAME from .env: {settings.KAGGLE_USERNAME}")
print(f"KAGGLE_KEY from .env: {'*' * len(settings.KAGGLE_KEY) if settings.KAGGLE_KEY else '(empty)'}")
print()

if not settings.KAGGLE_USERNAME or not settings.KAGGLE_KEY:
    print("❌ Credentials are not set in .env file!")
    print()
    print("Please add to .env:")
    print("  KAGGLE_USERNAME=your_username")
    print("  KAGGLE_KEY=your_api_key")
    sys.exit(1)

# Set environment variables
os.environ['KAGGLE_USERNAME'] = settings.KAGGLE_USERNAME
os.environ['KAGGLE_KEY'] = settings.KAGGLE_KEY

print("✓ Credentials loaded from .env")
print()
print("Testing Kaggle API connection...")

try:
    import kaggle
    kaggle.api.authenticate()
    
    # Try to list datasets as a test
    datasets = list(kaggle.api.dataset_list(search='medical', max_size=1))
    
    print("✓ Kaggle API authentication successful!")
    print(f"✓ Found {len(datasets)} dataset(s) in test search")
    print()
    print("You can now run: python scripts/download_dataset.py")
    
except Exception as e:
    print(f"❌ Kaggle authentication failed: {str(e)}")
    print()
    print("Troubleshooting:")
    print("1. Verify your credentials at: https://www.kaggle.com/account")
    print("2. Make sure you copied both username and key correctly")
    print("3. The key should be a long alphanumeric string")
    print("4. Try regenerating your API token if it's not working")
