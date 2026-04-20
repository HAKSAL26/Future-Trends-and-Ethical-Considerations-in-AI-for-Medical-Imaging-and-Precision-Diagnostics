# AI Diagnostic Platform

AI-powered diagnostic platform with intelligent medical chat assistant. This project combines a modern React frontend with a FastAPI backend powered by fine-tuned language models trained on medical dialogue datasets.

## Project Structure

```
ai-diagnos/
├── frontend/          # React application (Create React App)
├── backend/           # FastAPI + ML backend
└── .github/           # Project configuration
```

## Features

### Frontend
- 🎨 Modern, responsive UI with CSS Modules
- 📊 Interactive sections for trends, strategies, ethics, and outcomes
- 💬 Chat interface for AI diagnostic assistant (ready for integration)
- 🎯 Abstract-driven design highlighting AI governance and ethics

### Backend
- 🤖 Fine-tuned medical language model (BioGPT/DialoGPT)
- 📊 Kaggle dataset integration for training
- 💬 Multi-turn conversational AI with context
- 🚀 FastAPI with async support and auto-documentation
- 🔥 PyTorch + Transformers for state-of-the-art NLP
- 📈 Complete training pipeline with model persistence

## Quick Start

### Prerequisites
- Node.js 16+ (for frontend)
- Python 3.8+ (for backend)
- GPU recommended (optional, but significantly faster)
- Kaggle account + API credentials

### Frontend Setup

```bash
cd frontend
npm install
npm start
```

Frontend runs at `http://localhost:3000`

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
.\venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your Kaggle credentials

# Download and prepare dataset (optional)
python scripts/download_dataset.py

# Start API server
python main.py
```

Backend runs at `http://localhost:8000`
API docs at `http://localhost:8000/docs`

## Training the Model

### Option 1: Via Script
```bash
cd backend
python scripts/download_dataset.py
# Follow prompts to download and prepare medical dialogue dataset
```

### Option 2: Via API
```bash
# Start the server first
python main.py

# In another terminal or via HTTP client:
curl -X POST "http://localhost:8000/train" \
  -H "Content-Type: application/json" \
  -d '{
    "dataset_path": "./data/processed_dialogue.csv",
    "epochs": 3,
    "batch_size": 4
  }'
```

### Recommended Datasets (Kaggle)
- `kent0n-li/chatdoctor-200k` - Medical conversations
- `russellyates88/medical-questions-and-answers` - Medical Q&A
- `lavita/medical-qa-datasets` - Combined medical Q&A

## API Usage

### Chat with AI
```javascript
import chatApi from './services/chatApi';

const response = await chatApi.sendMessage(
  "What are the symptoms of diabetes?"
);

console.log(response.response); // AI's answer
console.log(response.conversation_id); // For follow-up
```

### Reset Conversation
```javascript
await chatApi.resetConversation(conversationId);
```

### Check Model Status
```javascript
const info = await chatApi.getModelInfo();
console.log(info.model_name, info.device);
```

## Configuration

### Frontend (.env)
```
REACT_APP_API_URL=http://localhost:8000
```

### Backend (.env)
```
# Model settings
MODEL_NAME=microsoft/BioGPT-Large
USE_GPU=True
MAX_LENGTH=512
TEMPERATURE=0.7

# Kaggle credentials
KAGGLE_USERNAME=your_username
KAGGLE_KEY=your_api_key

# Training settings
BATCH_SIZE=4
LEARNING_RATE=2e-5
EPOCHS=3
```

## Development

### Frontend Development
```bash
cd frontend
npm start          # Development server
npm run build      # Production build
npm test           # Run tests
```

### Backend Development
```bash
cd backend
python main.py     # Run with auto-reload
pytest tests/      # Run tests (when added)
```

## Architecture

### Frontend Stack
- **React** (CRA, no Vite)
- **CSS Modules** for styling
- **Fetch API** for backend communication

### Backend Stack
- **FastAPI** - Modern async Python web framework
- **PyTorch** - Deep learning framework
- **Transformers** (HuggingFace) - Pre-trained models
- **Datasets** - Data loading and processing
- **PEFT/LoRA** - Efficient fine-tuning

### Model Pipeline
1. Download medical dialogue dataset from Kaggle
2. Preprocess to "Patient: Q\nDoctor: A" format
3. Fine-tune pre-trained model (BioGPT, DialoGPT, etc.)
4. Serve via FastAPI with conversational context
5. Frontend consumes REST API for chat interface

## Hardware Requirements

### Minimum (CPU only)
- 8GB RAM
- 20GB disk space
- Slow inference (~5-10s per response)

### Recommended (GPU)
- 16GB+ GPU RAM (NVIDIA RTX 3090, A100, etc.)
- 32GB system RAM
- 50GB disk space
- Fast inference (~1-2s per response)

### Cloud Options
- AWS: p3.2xlarge (V100)
- GCP: n1-highmem-8 + T4/V100
- Azure: NC6s v3 (V100)

## Deployment

### Frontend (Static)
```bash
cd frontend
npm run build
# Deploy 'build' folder to Vercel, Netlify, S3, etc.
```

### Backend (Container - coming soon)
```bash
cd backend
docker build -t ai-diagnos-backend .
docker run -p 8000:8000 ai-diagnos-backend
```

## Troubleshooting

### Frontend Issues
- **API connection failed**: Ensure backend is running on port 8000
- **CORS errors**: Check `CORS_ORIGINS` in backend `.env`

### Backend Issues
- **Out of memory**: Reduce `BATCH_SIZE`, use smaller model, or use CPU
- **Model not loading**: Check `MODEL_NAME`, verify HuggingFace access
- **Kaggle download fails**: Verify credentials, accept dataset terms
- **Slow generation**: Enable GPU, reduce `MAX_LENGTH`

## Project Roadmap

- [x] Frontend UI with abstract content
- [x] Backend API structure
- [x] Chat model integration
- [x] Kaggle dataset pipeline
- [x] Training workflow
- [ ] Deploy chat UI component in frontend
- [ ] Add authentication
- [ ] Model performance monitoring
- [ ] Multi-modal support (images, EHR data)
- [ ] Docker containerization
- [ ] Production deployment guides

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

MIT

## Ethical Considerations

⚠️ **Important Medical Disclaimer**

This platform is designed for research and educational purposes only. It is NOT intended for:
- Clinical diagnosis
- Treatment recommendations
- Medical advice

Always consult qualified healthcare professionals for medical decisions.

### Responsible AI Principles
- **Transparency**: Model decisions should be explainable
- **Privacy**: Patient data must be protected
- **Bias**: Regular audits for fairness across demographics
- **Accountability**: Clear liability frameworks
- **Consent**: Patient-centered data usage policies

## Acknowledgments

- HuggingFace Transformers team
- Medical dialogue dataset contributors
- Open-source AI/ML community

## Support

For issues, questions, or contributions:
- Open an issue on GitHub
- Check the documentation
- Review backend README for ML-specific troubleshooting

---

Built with ❤️ for advancing responsible AI in healthcare
