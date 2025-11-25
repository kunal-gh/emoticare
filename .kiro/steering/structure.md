---
inclusion: always
---

# Project Structure

## File Organization

```
mental_health_sentiment_project/
├── app.py                    # Main Streamlit application entry point
├── sentiment.py              # VADER sentiment analysis module
├── therapist_model.py        # Phi-2 LLM response generation
├── utils.py                  # Data processing, cleaning, and visualization
├── requirements.txt          # Python package dependencies with versions
├── README.md                 # Project documentation and setup instructions
├── data/                     # Dataset directory
│   └── Mental_Health_and_Social_Media_Balance_Dataset.csv
├── venv/                     # Python virtual environment
└── __pycache__/              # Python bytecode cache
```

## Setup Documentation

- **README.md**: Contains comprehensive setup instructions, prerequisites, installation steps, and troubleshooting guidance
- **requirements.txt**: Lists all Python dependencies with specific version numbers for reproducible environments

## Module Responsibilities

### app.py
- Streamlit UI configuration and layout
- User input form handling
- Orchestrates sentiment analysis and chatbot response
- Renders dashboard visualizations

### sentiment.py
- VADER sentiment analyzer initialization
- `analyze_sentiment(text)`: Returns prediction, confidence, and scores
- Sentiment classification: positive (≥0.25), negative (≤-0.25), neutral

### therapist_model.py
- Loads Microsoft Phi-2 model and tokenizer
- `generate_therapy_response(user_text, sentiment, insights)`: Creates empathetic responses
- Incorporates dataset insights into prompt context

### utils.py
- `clean_text(text)`: Removes URLs, mentions, special characters
- `load_data()`: Loads CSV dataset with error handling
- `analyze_data(df)`: Extracts insights (averages, correlations, top platform)
- `plot_visuals(df)`: Generates matplotlib charts for dashboard
- `therapist_style_response()`: Fallback rule-based responses (currently unused)

## Data Flow

1. User submits text via Streamlit form
2. Text is cleaned (`utils.clean_text`)
3. Sentiment is analyzed (`sentiment.analyze_sentiment`)
4. Dataset insights are computed (`utils.analyze_data`)
5. LLM generates response (`therapist_model.generate_therapy_response`)
6. Results and visualizations are displayed

## Coding Conventions

- Functions use docstrings for documentation
- Error handling with try-except blocks
- Safe data access with `.get()` and null checks
- Consistent naming: snake_case for functions/variables
- Type hints not currently used but recommended for future additions
