from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List
from pydantic import field_validator


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    
    # API Configuration
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    API_RELOAD: bool = True
    
    # Model Configuration
    MODEL_NAME: str = "microsoft/BioGPT-Large"
    USE_GPU: bool = True
    MAX_LENGTH: int = 512
    TEMPERATURE: float = 0.7
    
    # Kaggle Configuration
    KAGGLE_USERNAME: str = ""
    KAGGLE_KEY: str = ""
    
    # Dataset Configuration
    DATASET_PATH: str = "./data/medical_dialogue.csv"
    FINE_TUNED_MODEL_PATH: str = "./models/fine_tuned"
    
    # Training Configuration
    BATCH_SIZE: int = 4
    LEARNING_RATE: float = 2e-5
    EPOCHS: int = 3
    SAVE_STEPS: int = 500
    
    # CORS
    CORS_ORIGINS: str = "http://localhost:3000,http://localhost:8000"
    
    @field_validator("CORS_ORIGINS", mode="before")
    @classmethod
    def parse_cors_origins(cls, v):
        """Parse CORS_ORIGINS from comma-separated string"""
        if isinstance(v, str):
            return v
        return ",".join(v) if isinstance(v, list) else v
    
    @property
    def cors_origins_list(self) -> List[str]:
        """Convert CORS_ORIGINS to list"""
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]


settings = Settings()
