from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn
from dotenv import load_dotenv
import os

from app.services.chat_service import ChatService
from app.config import settings

# Load environment variables
load_dotenv()

app = FastAPI(
    title="AI Diagnostic Chat API",
    description="Intelligent medical chat assistant powered by fine-tuned LLM",
    version="1.0.0"
)

# CORS middleware - allow frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (easier for dev/testing)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize chat service
chat_service = ChatService()


class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None
    max_length: Optional[int] = 512
    temperature: Optional[float] = 0.7


class ChatResponse(BaseModel):
    response: str
    conversation_id: str
    confidence: Optional[float] = None


class TrainingRequest(BaseModel):
    dataset_path: str
    epochs: Optional[int] = 3
    batch_size: Optional[int] = 4


@app.on_event("startup")
async def startup_event():
    """Load model on startup"""
    await chat_service.initialize()


@app.get("/")
async def root():
    return {
        "message": "AI Diagnostic Chat API",
        "version": "1.0.0",
        "status": "running"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    model_loaded = chat_service.is_model_loaded()
    return {
        "status": "healthy" if model_loaded else "model_not_loaded",
        "model_loaded": model_loaded
    }


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Send a message and receive a response from the AI assistant
    """
    try:
        response = await chat_service.generate_response(
            message=request.message,
            conversation_id=request.conversation_id,
            max_length=request.max_length,
            temperature=request.temperature
        )
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/chat/reset")
async def reset_conversation(conversation_id: str):
    """Reset a conversation history"""
    chat_service.reset_conversation(conversation_id)
    return {"message": "Conversation reset successfully"}


@app.post("/train")
async def train_model(request: TrainingRequest):
    """
    Fine-tune the model on a custom dataset
    Note: This is a long-running operation
    """
    try:
        result = await chat_service.train_model(
            dataset_path=request.dataset_path,
            epochs=request.epochs,
            batch_size=request.batch_size
        )
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/model/info")
async def model_info():
    """Get information about the current model"""
    return chat_service.get_model_info()


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=settings.API_RELOAD
    )
