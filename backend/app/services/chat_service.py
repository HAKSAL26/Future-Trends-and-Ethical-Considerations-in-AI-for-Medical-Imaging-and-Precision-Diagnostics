from typing import Optional, Dict, Any
import uuid
import logging
from pathlib import Path

import pandas as pd
import joblib
from scipy.sparse import save_npz, load_npz
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from app.config import settings

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ChatService:
    def __init__(self):
        self.vectorizer: Optional[TfidfVectorizer] = None
        self.tfidf_matrix = None
        self.metadata: Optional[pd.DataFrame] = None
        self.conversations = {}
        self.model_loaded = False
        self.model_dir = Path(settings.FINE_TUNED_MODEL_PATH) / "tfidf"
        
    async def initialize(self):
        """Load the TF-IDF retrieval model if it exists"""
        if self.model_dir.exists():
            try:
                self.vectorizer = joblib.load(self.model_dir / "vectorizer.joblib")
                self.tfidf_matrix = load_npz(self.model_dir / "matrix.npz")
                self.metadata = pd.read_csv(self.model_dir / "metadata.csv")
                self.model_loaded = True
                logger.info("TF-IDF retrieval model loaded successfully")
            except Exception as e:
                logger.error(f"Error loading retrieval model: {str(e)}")
                self.model_loaded = False
        else:
            logger.info("No trained retrieval model found. Train via /train first.")
    
    def is_model_loaded(self) -> bool:
        """Check if retrieval model is loaded"""
        return self.model_loaded
    
    async def generate_response(
        self,
        message: str,
        conversation_id: Optional[str] = None,
        max_length: int = 512,
        temperature: float = 0.7
    ) -> Dict[str, Any]:
        """Generate a response by retrieving the best matching answer"""
        if not self.model_loaded:
            raise RuntimeError("Model not trained. Please call /train with a dataset first.")
        
        if conversation_id is None:
            conversation_id = str(uuid.uuid4())
        
        if conversation_id not in self.conversations:
            self.conversations[conversation_id] = []
        
        self.conversations[conversation_id].append(f"Patient: {message}")
        
        query_vec = self.vectorizer.transform([message])
        scores = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
        best_idx = scores.argmax()
        best_row = self.metadata.iloc[best_idx]
        best_score = float(scores[best_idx])
        
        response_text = str(best_row.get("answer", ""))
        source = best_row.get("source")
        focus_area = best_row.get("focus_area")
        qtype = best_row.get("qtype")
        
        if source or focus_area or qtype:
            details = []
            if pd.notna(source):
                details.append(f"source: {source}")
            if pd.notna(focus_area):
                details.append(f"focus: {focus_area}")
            if pd.notna(qtype):
                details.append(f"type: {qtype}")
            if details:
                response_text = f"{response_text}\n\n({', '.join(details)})"
        
        self.conversations[conversation_id].append(f"Doctor: {response_text}")
        
        return {
            "response": response_text,
            "conversation_id": conversation_id,
            "confidence": best_score
        }
    
    def reset_conversation(self, conversation_id: str):
        """Reset conversation history"""
        if conversation_id in self.conversations:
            del self.conversations[conversation_id]
    
    async def train_model(
        self,
        dataset_path: str,
        epochs: int = 3,
        batch_size: int = 4
    ) -> Dict[str, Any]:
        """Train a TF-IDF retrieval model from a CSV dataset"""
        try:
            logger.info(f"Starting training with dataset: {dataset_path}")
            
            df = pd.read_csv(dataset_path)
            df.columns = [col.strip().lower() for col in df.columns]
            
            question_col = "question" if "question" in df.columns else None
            answer_col = "answer" if "answer" in df.columns else None
            
            if not question_col or not answer_col:
                raise ValueError(
                    "Dataset must contain 'question' and 'answer' columns. "
                    f"Found columns: {df.columns.tolist()}"
                )
            
            df = df.dropna(subset=[question_col, answer_col]).reset_index(drop=True)
            
            self.vectorizer = TfidfVectorizer(
                ngram_range=(1, 2),
                max_features=50000,
                stop_words="english"
            )
            
            self.tfidf_matrix = self.vectorizer.fit_transform(df[question_col].astype(str))
            self.metadata = df
            
            self.model_dir.mkdir(parents=True, exist_ok=True)
            joblib.dump(self.vectorizer, self.model_dir / "vectorizer.joblib")
            save_npz(self.model_dir / "matrix.npz", self.tfidf_matrix)
            self.metadata.to_csv(self.model_dir / "metadata.csv", index=False)
            
            self.model_loaded = True
            logger.info("Training completed successfully")
            
            return {
                "status": "success",
                "message": "TF-IDF training completed",
                "model_path": str(self.model_dir)
            }
            
        except Exception as e:
            logger.error(f"Training error: {str(e)}")
            raise
    
    def get_model_info(self) -> Dict[str, Any]:
        """Get information about the current model"""
        return {
            "model_type": "tfidf_retrieval",
            "model_loaded": self.model_loaded,
            "model_path": str(self.model_dir),
            "active_conversations": len(self.conversations)
        }
