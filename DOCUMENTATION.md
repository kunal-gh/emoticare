# 📚 EmotiCare AI - Technical Documentation

## Table of Contents
1. [Architecture Overview](#architecture-overview)
2. [System Requirements](#system-requirements)
3. [Installation Guide](#installation-guide)
4. [Application Structure](#application-structure)
5. [AI Models](#ai-models)
6. [Data Flow](#data-flow)
7. [API Reference](#api-reference)
8. [Configuration](#configuration)
9. [Deployment](#deployment)
10. [Testing](#testing)
11. [Performance](#performance)
12. [Security](#security)

---

## Architecture Overview

### High-Level Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    User Interface                        │
│              (Streamlit Web Application)                 │
└──────────────────┬──────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────┐
│                 Application Layer                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │   Session    │  │  Question    │  │   Response   │ │
│  │  Management  │  │   System     │  │  Generator   │ │
│  └──────────────┘  └──────────────┘  └──────────────┘ │
└──────────────────┬──────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────┐
│                   AI/ML Layer                            │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │   Emotion    │  │  Sentiment   │  │   Pattern    │ │
│  │  Detection   │  │   Analysis   │  │  Recognition │ │
│  └──────────────┘  └──────────────┘  └──────────────┘ │
└──────────────────┬──────────────────────────────────────┘
                   │
┌──────────────────▼──────────────────────────────────────┐
│                   Data Layer                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │     JSON     │  │   Session    │  │    Model     │ │
│  │   Storage    │  │    State     │  │    Cache     │ │
│  └──────────────┘  └──────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────┘
```

### Component Interaction

```
User Input → Question System → AI Analysis → Response Generation → Data Storage
     ↓              ↓               ↓               ↓                  ↓
  Validation   Answer Collection  Emotion      Personalization    JSON File
                                 Detection
```

---

## System Requirements

### Minimum Requirements
- **OS**: Windows 10, macOS 10.14+, Linux (Ubuntu 18.04+)
- **Python**: 3.8 or higher
- **RAM**: 4GB
- **Disk Space**: 3GB (2GB for models, 1GB for application)
- **Internet**: Required for initial model downloads

### Recommended Requirements
- **OS**: Windows 11, macOS 12+, Linux (Ubuntu 20.04+)
- **Python**: 3.9 or higher
- **RAM**: 8GB
- **Disk Space**: 5GB
- **CPU**: Multi-core processor for faster inference
- **Internet**: Broadband connection

---

## Installation Guide

### Step-by-Step Installation

#### 1. Environment Setup

**Windows:**
```powershell
# Check Python version
python --version

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\activate

# Upgrade pip
python -m pip install --upgrade pip
```

**macOS/Linux:**
```bash
# Check Python version
python3 --version

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip
```

#### 2. Dependency Installation

```bash
# Install all dependencies
pip install -r requirements.txt

# Verify installation
pip list
```

#### 3. Model Download (Automatic)

Models are downloaded automatically on first run:
- **DistilBERT Emotion Model**: ~250MB
- **RoBERTa Sentiment Model**: ~500MB

#### 4. First Run

```bash
# Start the application
streamlit run app.py

# Or use the batch file (Windows)
RUN_EMOTICAREAI.bat
```

---

## Application Structure

### File Organization

```
emoticareai/
│
├── app.py                          # Main application file (500+ lines)
│   ├── Configuration
│   ├── Session State Management
│   ├── Model Loading Functions
│   ├── Data Processing Functions
│   ├── UI Components
│   └── Main Application Logic
│
├── requirements.txt                # Python dependencies
│   ├── streamlit>=1.28.0
│   ├── transformers>=4.35.0
│   ├── torch>=2.0.0
│   ├── plotly>=5.18.0
│   ├── pandas>=2.1.0
│   └── scikit-learn>=1.3.0
│
├── RUN_EMOTICAREAI.bat            # Windows launcher
├── README.md                       # User documentation
├── DOCUMENTATION.md                # This file
├── NEW_FLOW_GUIDE.md              # Conversation flow guide
├── LICENSE                         # MIT License
├── .gitignore                     # Git ignore rules
│
├── data/                          # Optional sample data
│   └── Mental_Health_and_Social_Media_Balance_Dataset.csv
│
└── user_data/                     # User conversation history
    ├── {user_id_1}.json
    ├── {user_id_2}.json
    └── ...
```

### Code Structure

#### Main Components

1. **Configuration & Styling** (Lines 1-200)
   - Page configuration
   - Custom CSS
   - Theme definitions

2. **Session State** (Lines 201-220)
   - User ID management
   - Conversation history
   - Model caching
   - Question tracking

3. **Data Management** (Lines 221-280)
   - User ID generation
   - Conversation saving
   - History loading
   - Pattern analysis

4. **AI Functions** (Lines 281-400)
   - Model loading
   - Emotion detection
   - Sentiment analysis
   - Response generation

5. **UI Components** (Lines 401-600)
   - Chat interface
   - Question system
   - Results display
   - Analytics dashboard

---

## AI Models

### Emotion Detection Model

**Model**: `bhadresh-savani/distilbert-base-uncased-emotion`

**Architecture**:
- Base: DistilBERT (66M parameters)
- Fine-tuned on emotion datasets
- 6 emotion categories

**Emotions Detected**:
1. **Joy** - Happiness, contentment, pleasure
2. **Sadness** - Grief, melancholy, disappointment
3. **Anger** - Frustration, irritation, rage
4. **Fear** - Anxiety, worry, apprehension
5. **Surprise** - Shock, amazement, wonder
6. **Love** - Affection, care, warmth

**Performance**:
- Inference time: ~100-200ms
- Accuracy: ~85% on test set
- Multi-label: Yes (detects multiple emotions)

**Usage**:
```python
emotion_model = pipeline(
    "text-classification",
    model="bhadresh-savani/distilbert-base-uncased-emotion",
    top_k=None
)

results = emotion_model("I'm feeling anxious")
# Output: [
#   {"label": "fear", "score": 0.85},
#   {"label": "sadness", "score": 0.45},
#   ...
# ]
```

### Sentiment Analysis Model

**Model**: `cardiffnlp/twitter-roberta-base-sentiment-latest`

**Architecture**:
- Base: RoBERTa (125M parameters)
- Trained on Twitter data
- 3 sentiment categories

**Sentiments**:
1. **Positive** - Optimistic, uplifting
2. **Negative** - Pessimistic, concerning
3. **Neutral** - Balanced, informational

**Performance**:
- Inference time: ~150-250ms
- Accuracy: ~90% on social media text
- Handles informal language well

**Usage**:
```python
sentiment_model = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment-latest"
)

result = sentiment_model("I'm feeling great!")
# Output: {"label": "positive", "score": 0.95}
```

---

## Data Flow

### Conversation Flow Diagram

```
┌─────────────────────────────────────────────────────────┐
│ 1. User enters initial message                          │
│    "I'm feeling anxious about my presentation"          │
└──────────────────┬──────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────┐
│ 2. System enters question mode                          │
│    - Stores initial message                             │
│    - Initializes question counter                       │
└──────────────────┬──────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────┐
│ 3. Ask Question 1: "When did you start feeling this?"  │
│    User answers: "Yesterday evening"                    │
└──────────────────┬──────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────┐
│ 4. Ask Question 2: "What triggered these emotions?"    │
│    User answers: "Boss announced presentation"          │
└──────────────────┬──────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────┐
│ 5. Ask Question 3: "How intense (1-10)?"               │
│    User answers: "8 out of 10"                          │
└──────────────────┬──────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────┐
│ 6. Ask Question 4: "Experienced before?"               │
│    User answers: "Yes, always nervous about speaking"   │
└──────────────────┬──────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────┐
│ 7. Ask Question 5: "What would help?"                  │
│    User answers: "Practice and breathing exercises"     │
└──────────────────┬──────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────┐
│ 8. Combine all text for analysis                       │
│    Initial + Answer1 + Answer2 + ... + Answer5         │
└──────────────────┬──────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────┐
│ 9. AI Analysis                                          │
│    ├─ Emotion Detection (DistilBERT)                   │
│    ├─ Sentiment Analysis (RoBERTa)                     │
│    └─ Pattern Recognition (Historical data)            │
└──────────────────┬──────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────┐
│ 10. Generate Comprehensive Response                     │
│     ├─ Timeline analysis                                │
│     ├─ Trigger identification                           │
│     ├─ Intensity assessment                             │
│     ├─ Pattern insights                                 │
│     └─ Personalized recommendations                     │
└──────────────────┬──────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────┐
│ 11. Save to user_data/{user_id}.json                   │
│     - Timestamp                                         │
│     - All messages and answers                          │
│     - Emotion/sentiment results                         │
│     - AI response                                       │
└──────────────────┬──────────────────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────────────────┐
│ 12. Display results to user                             │
│     - Emotion cards                                     │
│     - Sentiment indicator                               │
│     - Comprehensive analysis                            │
└─────────────────────────────────────────────────────────┘
```

---

## API Reference

### Core Functions

#### `load_emotion_model()`
Loads and caches the emotion detection model.

**Returns**: `pipeline` object

**Example**:
```python
emotion_model = load_emotion_model()
results = emotion_model("I'm happy")
```

#### `load_sentiment_model()`
Loads and caches the sentiment analysis model.

**Returns**: `pipeline` object

#### `get_user_id(username: str) -> str`
Generates a unique user ID from username.

**Parameters**:
- `username` (str): User's name

**Returns**: 12-character hash string

**Example**:
```python
user_id = get_user_id("John Doe")
# Returns: "abc123def456"
```

#### `save_conversation(...)`
Saves conversation to user's JSON file.

**Parameters**:
- `user_id` (str): User's unique ID
- `message` (str): Initial message
- `emotion_data` (list): Emotion detection results
- `sentiment_data` (dict): Sentiment analysis results
- `ai_response` (str): Generated response
- `follow_up_q` (str, optional): Follow-up question

#### `load_user_history(user_id: str) -> dict`
Loads user's conversation history.

**Returns**: Dictionary with user data

#### `analyze_emotion_patterns(conversations: list) -> dict`
Analyzes emotional patterns from conversation history.

**Returns**: Dictionary with pattern statistics

#### `generate_comprehensive_response(...) -> str`
Generates comprehensive AI therapy response.

**Parameters**:
- `initial_message` (str): User's first message
- `answers_dict` (dict): Q&A pairs
- `emotion_data` (list): Emotion results
- `sentiment_data` (dict): Sentiment results
- `user_patterns` (dict): Historical patterns

**Returns**: Markdown-formatted response string

---

## Configuration

### Environment Variables

Create a `.env` file (optional):

```env
# Model Configuration
EMOTION_MODEL=bhadresh-savani/distilbert-base-uncased-emotion
SENTIMENT_MODEL=cardiffnlp/twitter-roberta-base-sentiment-latest

# Application Settings
APP_PORT=8501
APP_HOST=localhost

# Data Storage
DATA_DIR=user_data
```

### Streamlit Configuration

Create `.streamlit/config.toml`:

```toml
[server]
port = 8501
headless = true
enableCORS = false

[browser]
gatherUsageStats = false

[theme]
primaryColor = "#00d4ff"
backgroundColor = "#1a1a2e"
secondaryBackgroundColor = "#16213e"
textColor = "#ffffff"
```

---

## Deployment

### Local Deployment

```bash
streamlit run app.py
```

### Docker Deployment

Create `Dockerfile`:

```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

Build and run:

```bash
docker build -t emoticareai .
docker run -p 8501:8501 emoticareai
```

### Cloud Deployment

#### Streamlit Cloud
1. Push to GitHub
2. Connect to Streamlit Cloud
3. Deploy automatically

#### Heroku
Create `Procfile`:
```
web: streamlit run app.py --server.port=$PORT
```

#### AWS/GCP/Azure
Use Docker container deployment

---

## Testing

### Manual Testing Checklist

- [ ] User profile creation
- [ ] Initial message input
- [ ] All 5 questions answered
- [ ] Comprehensive analysis generated
- [ ] Emotion detection accuracy
- [ ] Sentiment analysis accuracy
- [ ] Data persistence
- [ ] Chart visualization
- [ ] History retrieval
- [ ] Pattern recognition

### Performance Testing

```python
import time

# Test emotion detection speed
start = time.time()
results = emotion_model("Test message")
print(f"Emotion detection: {time.time() - start:.2f}s")

# Test sentiment analysis speed
start = time.time()
result = sentiment_model("Test message")
print(f"Sentiment analysis: {time.time() - start:.2f}s")
```

---

## Performance

### Optimization Tips

1. **Model Caching**: Models are cached in session state
2. **Lazy Loading**: Models load only when needed
3. **Batch Processing**: Combine text for single inference
4. **Data Compression**: JSON files are compact

### Performance Metrics

- **First Load**: 30-60 seconds (model download)
- **Subsequent Loads**: 2-3 seconds
- **Emotion Detection**: 100-200ms
- **Sentiment Analysis**: 150-250ms
- **Total Analysis Time**: 1-2 seconds

---

## Security

### Data Privacy

- All data stored locally
- No external API calls (except model inference)
- User IDs are hashed
- No PII collected

### Best Practices

1. **Don't commit** `user_data/` to version control
2. **Use HTTPS** in production
3. **Sanitize inputs** before processing
4. **Regular backups** of user data
5. **Keep dependencies updated**

---

## Troubleshooting

### Common Issues

#### Model Loading Fails
```python
# Solution: Clear cache and reload
import shutil
shutil.rmtree("~/.cache/huggingface")
```

#### Memory Issues
```python
# Solution: Use smaller models or reduce batch size
# Edit app.py to use lighter models
```

#### Port Conflicts
```bash
# Solution: Use different port
streamlit run app.py --server.port 8502
```

---

## Changelog

### Version 1.0.0 (2025-01-15)
- Initial release
- Emotion detection with DistilBERT
- Sentiment analysis with RoBERTa
- Interactive questioning system
- Comprehensive analysis
- Dark modern UI
- Pattern recognition
- Data persistence

---

## Future Enhancements

### Planned Features
- Voice input support
- Multi-language support
- Export to PDF
- Mobile app
- Advanced analytics
- Group sessions
- Mood prediction

---

## Support

For technical support:
- GitHub Issues: [Create Issue](https://github.com/yourusername/emoticareai/issues)
- Email: support@emoticareai.com
- Documentation: [README.md](README.md)

---

**Last Updated**: January 2025
**Version**: 1.0.0
**Maintainer**: Your Name
