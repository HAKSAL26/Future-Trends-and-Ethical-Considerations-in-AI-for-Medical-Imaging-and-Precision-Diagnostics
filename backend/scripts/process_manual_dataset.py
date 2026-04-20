"""
Process manually downloaded Kaggle datasets
Use this if you downloaded a dataset manually from Kaggle's website
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from app.services.dataset_service import DatasetDownloader
import os

def main():
    print("=" * 60)
    print("Manual Dataset Processor")
    print("=" * 60)
    print()
    print("This script processes CSV files you've manually downloaded from Kaggle")
    print()
    
    # Check for files in data/raw directory
    raw_dir = Path("./data/raw")
    
    if not raw_dir.exists():
        print(f"Creating directory: {raw_dir}")
        raw_dir.mkdir(parents=True, exist_ok=True)
        print()
        print("Please place your downloaded CSV files in:")
        print(f"  {raw_dir.absolute()}")
        print()
        print("Then run this script again.")
        return
    
    # Find CSV files
    csv_files = list(raw_dir.glob("*.csv"))
    
    if not csv_files:
        print("No CSV files found in data/raw/")
        print()
        print("Please:")
        print("1. Download a dataset from Kaggle manually")
        print("2. Extract the CSV file(s)")
        print(f"3. Place them in: {raw_dir.absolute()}")
        print("4. Run this script again")
        return
    
    print(f"Found {len(csv_files)} CSV file(s):")
    for i, f in enumerate(csv_files, 1):
        size_mb = f.stat().st_size / (1024 * 1024)
        print(f"  {i}. {f.name} ({size_mb:.1f} MB)")
    print()
    
    choice = input(f"Select file to process (1-{len(csv_files)}): ").strip()
    
    try:
        idx = int(choice) - 1
        input_file = csv_files[idx]
    except (ValueError, IndexError):
        print("Invalid selection")
        return
    
    print()
    print(f"Processing: {input_file.name}")
    print()
    
    downloader = DatasetDownloader()
    
    try:
        output_file = "./data/processed_dialogue.csv"
        processed_path = downloader.prepare_medical_dialogue_dataset(
            input_file=str(input_file),
            output_file=output_file
        )
        
        print()
        print("=" * 60)
        print("✓ Processing complete!")
        print("=" * 60)
        print(f"Processed dataset: {processed_path}")
        print()
        print("Next steps:")
        print("1. Start the API: python main.py")
        print("2. Train model via API:")
        print(f"   POST /train with dataset_path: {output_file}")
        print()
        
    except Exception as e:
        print(f"Error: {str(e)}")
        print()
        print("Common issues:")
        print("- Make sure the CSV has question/answer columns")
        print("- Check that the file isn't corrupted")
        print("- Verify the CSV format is valid")


if __name__ == "__main__":
    main()
