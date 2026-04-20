# AI Diagnostic Platform - Backend

FastAPI backend with intelligent medical chat assistant powered by fine-tuned language models.

## Features

- 🤖 **Fine-tuned Medical LLM**: Specialized chat model for medical diagnostics
- 📊 **Kaggle Dataset Integration**: Download and train on medical dialogue datasets
- 💬 **Conversational AI**: Context-aware multi-turn conversations
- 🚀 **FastAPI**: Modern, async Python API with automatic documentation
- 🔥 **PyTorch + Transformers**: State-of-the-art NLP framework
- 📈 **Training Pipeline**: Fine-tune models on custom medical datasets

## Quick Start

### 1. Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

### 2. Configure Environment

Copy `.env.example` to `.env` and configure:

```bash
cp .env.example .env
```

Edit `.env` with your settings:
- Set `KAGGLE_USERNAME` and `KAGGLE_KEY` for dataset downloads
- Adjust model settings (`MODEL_NAME`, `USE_GPU`, etc.)

### 3. Download Dataset

Recommended medical dialogue datasets from Kaggle:
- `kent0n-li/chatdoctor-200k` - Medical conversations
- `russellyates88/medical-questions-and-answers` - Medical Q&A
- `lavita/medical-qa-datasets` - Multiple medical Q&A sources

```python
from app.services.dataset_service import DatasetDownloader

downloader = DatasetDownloader()
dataset_path = downloader.download_dataset("russellyates88/medical-questions-and-answers")
processed = downloader.prepare_medical_dialogue_dataset(
    input_file=f"{dataset_path}/Questions.csv",
    output_file="./data/processed_dialogue.csv"
)
```

### 4. Run API Server

```bash
# Development mode
python main.py

# Or with uvicorn directly
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

API will be available at: `http://localhost:8000`

Interactive docs at: `http://localhost:8000/docs`

## API Endpoints

### Chat

**POST** `/chat`

```json
{
  "message": "What are the symptoms of diabetes?",
  "conversation_id": "optional-uuid",
  "max_length": 512,
  "temperature": 0.7
}
```

Response:
```json
{
  "response": "Common symptoms include...",
  "conversation_id": "uuid",
  "confidence": 0.85
}
```

### Train Model

**POST** `/train`

```json
{
  "dataset_path": "./data/processed_dialogue.csv",
  "epochs": 3,
  "batch_size": 4
}
```

### Model Info

**GET** `/model/info`

Returns current model configuration and status.

### Health Check

**GET** `/health`

Check API and model status.

## Project Structure

```
backend/
├── main.py                 # FastAPI application entry point
├── requirements.txt        # Python dependencies
├── .env.example           # Environment configuration template
├── app/
│   ├── config.py          # App configuration
│   └── services/
│       ├── chat_service.py      # Chat model service
│       └── dataset_service.py   # Dataset download/processing
├── data/                  # Datasets (not in git)
├── models/                # Trained models (not in git)
└── logs/                  # Application logs
```

## Training Your Model

1. **Download dataset** using `dataset_service.py`
2. **Preprocess** to format: `"Patient: <Q>\nDoctor: <A>"`
3. **Train** via API or script:

```python
# Via API
import httpx

response = httpx.post(
    "http://localhost:8000/train",
    json={
        "dataset_path": "./data/processed_dialogue.csv",
        "epochs": 3,
        "batch_size": 4
    },
    timeout=None  # Training can take hours
)
```

4. **Model saves** to `FINE_TUNED_MODEL_PATH`
5. **Auto-loads** on next startup

## Models Supported

### Recommended Medical LLMs:
- **microsoft/BioGPT-Large** (default) - Biomedical domain
- **microsoft/DialoGPT-medium** - Conversational
- **facebook/opt-1.3b** - General purpose
- **meta-llama/Llama-2-7b-chat-hf** - Chat optimized (requires access)

### Hardware Requirements:
- **CPU**: Any model (slow)
- **GPU (8GB+)**: Small models (DialoGPT, BioGPT)
- **GPU (16GB+)**: Medium models (OPT-1.3b)
- **GPU (24GB+)**: Large models (Llama-2-7b)

## Kaggle API Setup

1. Go to https://www.kaggle.com/account
2. Create API token (downloads `kaggle.json`)
3. Add credentials to `.env`:
   ```
   KAGGLE_USERNAME=your_username
   KAGGLE_KEY=your_key
   ```

## Development

### Run Tests
```bash
pytest tests/
```

### Format Code
```bash
black app/
isort app/
```

### Type Checking
```bash
mypy app/
```

## Production Deployment

### Docker (coming soon)
```bash
docker build -t ai-diagnos-backend .
docker run -p 8000:8000 ai-diagnos-backend
```

### Cloud Deployment
- Use GPU instances (AWS p3, GCP n1-highmem + GPU)
- Set `API_RELOAD=False` in production
- Use proper secrets management for API keys

## Troubleshooting

### Out of Memory
- Reduce `BATCH_SIZE`
- Use smaller model
- Enable gradient checkpointing
- Use CPU (slower but works)

### Slow Generation
- Use GPU if available
- Reduce `MAX_LENGTH`
- Use smaller model
- Enable FP16 (`torch.float16`)

### Model Not Loading
- Check `MODEL_NAME` in `.env`
- Verify HuggingFace access (some models need approval)
- Check disk space for model downloads

## License

MIT

## Notes

⚠️ **Medical Disclaimer**: This is a research/educational tool. Not for clinical diagnosis. Always consult healthcare professionals.

📝 Models may require significant compute resources. Start with smaller models for testing.
