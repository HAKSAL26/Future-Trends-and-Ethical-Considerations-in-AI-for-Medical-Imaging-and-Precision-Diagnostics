"""
Kaggle Dataset Downloader
Downloads medical dialogue datasets from Kaggle for training
"""

import os
import kaggle
from pathlib import Path
import pandas as pd
from typing import Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DatasetDownloader:
    """
    Download and prepare datasets from Kaggle
    
    Recommended datasets:
    - kent0n-li/chatdoctor-200k
    - tolgadincer/labeled-chest-xray-images
    - russellyates88/medical-questions-and-answers
    """
    
    def __init__(self, kaggle_username: str = None, kaggle_key: str = None):
        # Set environment variables before importing/using kaggle API
        if kaggle_username and kaggle_key:
            os.environ['KAGGLE_USERNAME'] = kaggle_username
            os.environ['KAGGLE_KEY'] = kaggle_key
        
        # Also try to load from .env via app config
        try:
            from app.config import settings
            if settings.KAGGLE_USERNAME:
                os.environ['KAGGLE_USERNAME'] = settings.KAGGLE_USERNAME
            if settings.KAGGLE_KEY:
                os.environ['KAGGLE_KEY'] = settings.KAGGLE_KEY
        except Exception:
            pass
        
        # Don't authenticate here - do it lazily when needed
        self._authenticated = False
    
    def _ensure_authenticated(self):
        """Authenticate with Kaggle API (lazy initialization)"""
        if not self._authenticated:
            try:
                kaggle.api.authenticate()
                self._authenticated = True
            except Exception as e:
                logger.warning(f"Kaggle authentication not configured: {e}")
                raise RuntimeError(
                    "Kaggle authentication required. "
                    "Please set KAGGLE_USERNAME and KAGGLE_KEY in .env file "
                    "or visit the dataset on Kaggle.com to download manually."
                )
    
    def download_dataset(
        self,
        dataset_name: str,
        output_dir: str = "./data",
        force: bool = False
    ) -> str:
        """
        Download a dataset from Kaggle
        
        Args:
            dataset_name: Kaggle dataset identifier (e.g., 'username/dataset-name')
            output_dir: Directory to save the dataset
            force: Force re-download if already exists
        
        Returns:
            Path to the downloaded dataset
        """
        
        # Ensure authenticated before attempting download
        self._ensure_authenticated()
        
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        dataset_path = output_path / dataset_name.split('/')[-1]
        
        if dataset_path.exists() and not force:
            logger.info(f"Dataset already exists at {dataset_path}")
            return str(dataset_path)
        
        try:
            logger.info(f"Downloading dataset: {dataset_name}")
            kaggle.api.dataset_download_files(
                dataset_name,
                path=str(output_path),
                unzip=True
            )
            logger.info(f"Dataset downloaded successfully to {output_path}")
            return str(output_path)
            
        except Exception as e:
            logger.error(f"Error downloading dataset: {str(e)}")
            raise
    
    def prepare_medical_dialogue_dataset(
        self,
        input_file: str,
        output_file: str = "./data/processed_dialogue.csv"
    ) -> str:
        """
        Prepare a medical dialogue dataset for training
        Converts to the format: "Patient: <question>\nDoctor: <answer>"
        """
        
        try:
            logger.info(f"Processing dataset: {input_file}")
            
            # Read the dataset
            df = pd.read_csv(input_file)
            
            # Detect common column names
            question_col = None
            answer_col = None
            
            for col in df.columns:
                col_lower = col.lower()
                if 'question' in col_lower or 'patient' in col_lower or 'input' in col_lower:
                    question_col = col
                elif 'answer' in col_lower or 'doctor' in col_lower or 'response' in col_lower or 'output' in col_lower:
                    answer_col = col
            
            if not question_col or not answer_col:
                raise ValueError(
                    f"Could not identify question/answer columns. "
                    f"Available columns: {df.columns.tolist()}"
                )
            
            logger.info(f"Using columns: {question_col} (Q), {answer_col} (A)")
            
            # Create formatted text
            df['text'] = df.apply(
                lambda row: f"Patient: {row[question_col]}\nDoctor: {row[answer_col]}",
                axis=1
            )
            
            # Save processed dataset
            output_path = Path(output_file)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            df[['text']].to_csv(output_file, index=False)
            
            logger.info(f"Processed dataset saved to {output_file}")
            logger.info(f"Total samples: {len(df)}")
            
            return output_file
            
        except Exception as e:
            logger.error(f"Error processing dataset: {str(e)}")
            raise


# Example usage
if __name__ == "__main__":
    # Example: Download and prepare a medical QA dataset
    downloader = DatasetDownloader()
    
    # Download dataset (uncomment to use)
    # dataset_path = downloader.download_dataset("russellyates88/medical-questions-and-answers")
    
    # Prepare dataset for training
    # processed_path = downloader.prepare_medical_dialogue_dataset(
    #     input_file="./data/raw/medical_qa.csv",
    #     output_file="./data/processed_dialogue.csv"
    # )
    
    print("Dataset downloader ready. Configure with your Kaggle credentials in .env")
