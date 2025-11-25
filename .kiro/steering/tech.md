---
inclusion: always
---

# Technology Stack

## Core Technologies

- **Python 3.x**: Primary language
- **Streamlit**: Web application framework for the UI
- **PyTorch**: Deep learning framework (CPU mode)
- **Transformers (Hugging Face)**: LLM integration

## Key Libraries

### ML/NLP
- `transformers`: Microsoft Phi-2 model for text generation
- `torch`: PyTorch for model inference
- `nltk`: VADER sentiment analysis

### Data & Visualization
- `pandas`: Dataset loading and analysis
- `matplotlib`: Chart generation

### Text Processing
- `re`: Regular expressions for text cleaning

## Model Configuration

- **LLM**: `microsoft/phi-2`
- **Device**: CPU (torch.float32)
- **Generation params**: max_new_tokens=180, temperature=0.7, top_p=0.9

## Dependency Management

All project dependencies are specified in `requirements.txt` at the project root. This ensures consistent environments across different machines and simplifies setup.

## Common Commands

### Setup
```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (Linux/macOS)
source venv/bin/activate

# Install dependencies from requirements.txt
pip install -r requirements.txt
```

For detailed setup instructions, see `README.md` in the project root.

### Running the Application
```bash
# Start Streamlit app
streamlit run app.py
```

### NLTK Setup
The app automatically downloads VADER lexicon on first run if not present.

## Data Requirements

- Dataset must be CSV format
- Expected location: `data/Mental_Health_and_Social_Media_Balance_Dataset.csv`
- Required columns: Daily_Screen_Time(hrs), Sleep_Quality(1-10), Stress_Level(1-10), Happiness_Index(1-10), Social_Media_Platform
