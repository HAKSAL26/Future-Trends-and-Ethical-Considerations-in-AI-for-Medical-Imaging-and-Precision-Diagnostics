"""
Example script to download and prepare medical dialogue datasets
Run this script to set up training data
"""

import sys
from pathlib import Path
import os

# Add parent directory to path so we can import app
sys.path.insert(0, str(Path(__file__).parent.parent))

# Load config and set environment variables BEFORE importing kaggle
from app.config import settings

os.environ['KAGGLE_USERNAME'] = settings.KAGGLE_USERNAME
os.environ['KAGGLE_KEY'] = settings.KAGGLE_KEY

from app.services.dataset_service import DatasetDownloader

def main():
    print("=" * 60)
    print("AI Diagnostic Platform - Dataset Setup")
    print("=" * 60)
    print()
    
    # Initialize downloader
    print("Initializing Kaggle downloader...")
    print("Make sure you have set KAGGLE_USERNAME and KAGGLE_KEY in .env")
    print()
    
    downloader = DatasetDownloader()
    
    # Available medical datasets
    datasets = {
        "1": {
            "name": "kent0n-li/chatdoctor-200k",
            "description": "ChatDoctor 200K medical conversations",
            "file": "chatdoctor200k.json"
        },
        "2": {
            "name": "russellyates88/medical-questions-and-answers",
            "description": "Medical Q&A dataset",
            "file": "Questions.csv"
        },
        "3": {
            "name": "lavita/medical-qa-datasets",
            "description": "Combined medical Q&A",
            "file": "medical_questions_pairs.csv"
        }
    }
    
    print("Available datasets:")
    for key, dataset in datasets.items():
        print(f"  {key}. {dataset['description']}")
        print(f"     Kaggle: {dataset['name']}")
    print()
    
    choice = input("Select dataset (1-3) or 'q' to quit: ").strip()
    
    if choice.lower() == 'q':
        print("Exiting...")
        sys.exit(0)
    
    if choice not in datasets:
        print("Invalid choice!")
        sys.exit(1)
    
    selected = datasets[choice]
    
    print()
    print(f"Downloading: {selected['description']}")
    print(f"Dataset: {selected['name']}")
    print()
    
    try:
        # Download dataset
        dataset_path = downloader.download_dataset(
            dataset_name=selected['name'],
            output_dir="./data/raw"
        )
        
        print(f"✓ Downloaded to: {dataset_path}")
        print()
        
        # Find the data file
        data_dir = Path(dataset_path)
        possible_files = list(data_dir.glob("*.csv")) + list(data_dir.glob("*.json"))
        
        if not possible_files:
            print("No CSV or JSON files found in downloaded dataset")
            print("Please check the data directory and process manually")
            sys.exit(1)
        
        print("Found files:")
        for i, f in enumerate(possible_files, 1):
            print(f"  {i}. {f.name}")
        print()
        
        file_choice = input(f"Select file to process (1-{len(possible_files)}): ").strip()
        
        try:
            file_idx = int(file_choice) - 1
            input_file = possible_files[file_idx]
        except (ValueError, IndexError):
            print("Invalid file selection")
            sys.exit(1)
        
        print()
        print(f"Processing: {input_file.name}")
        
        # Process dataset
        output_file = "./data/processed_dialogue.csv"
        processed_path = downloader.prepare_medical_dialogue_dataset(
            input_file=str(input_file),
            output_file=output_file
        )
        
        print()
        print("=" * 60)
        print("✓ Dataset setup complete!")
        print("=" * 60)
        print(f"Processed dataset: {processed_path}")
        print()
        print("Next steps:")
        print("1. Start the API server: python main.py")
        print("2. Train the model via API:")
        print(f"   POST /train with dataset_path: {output_file}")
        print("3. Or modify train_model.py to train directly")
        print()
        
    except Exception as e:
        print(f"Error: {str(e)}")
        print()
        print("Troubleshooting:")
        print("1. Check your Kaggle credentials in .env")
        print("2. Make sure you've accepted the dataset terms on Kaggle")
        print("3. Check your internet connection")
        sys.exit(1)


if __name__ == "__main__":
    main()
