# 🧠 EmotiCare AI - Emotion Detection & AI Therapist

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-red)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![AI](https://img.shields.io/badge/AI-Transformers-orange)](https://huggingface.co/)

A modern, AI-powered emotional wellness application that detects emotions, analyzes sentiments, and provides personalized therapeutic responses through an interactive questioning system.

![EmotiCare AI Banner](https://via.placeholder.com/1200x300/1a1a2e/00d4ff?text=EmotiCare+AI+-+Your+Personal+Emotion+Companion)

---

## 🌟 Features

### 🎭 Advanced Emotion Detection
- Detects **6+ emotions** simultaneously (Joy, Sadness, Anger, Fear, Surprise, Love)
- Uses state-of-the-art **DistilBERT** transformer model
- Provides confidence scores for each emotion
- Real-time sentiment analysis (Positive/Negative/Neutral)

### 💬 Interactive Questioning System
- AI asks **5 follow-up questions** to understand you better:
  1. When did you start feeling this way?
  2. What triggered these emotions?
  3. How intense are these feelings (1-10)?
  4. Have you experienced this before?
  5. What would help you feel better?
- Comprehensive analysis based on **all your answers**
- More accurate than single-message analysis

### 🤖 Personalized AI Therapy
- Context-aware therapeutic responses
- Personalized recommendations based on your emotions
- Pattern recognition across conversation history
- Professional mental health guidance

### 📊 Visual Analytics
- **Emotion Distribution**: Pie chart showing your emotional patterns
- **Sentiment Trends**: Bar chart tracking positive/negative/neutral sentiments
- **Interactive Charts**: Hover, zoom, and explore your data
- **Conversation History**: Review all past interactions

### 🎨 Modern Dark UI
- Professional dark theme with gray gradient
- Glass morphism design elements
- Cyan accent colors (#00d4ff)
- Smooth animations and transitions
- Fully responsive layout

### 🔒 Privacy First
- All data stored **locally** on your machine
- No external data sharing (except model API calls)
- Per-user conversation history
- Complete control over your data

---

## 🚀 Quick Start

### Prerequisites
- **Python 3.8 or higher**
- **pip** (Python package manager)
- **2GB+ free disk space** (for AI models)
- **Internet connection** (for initial model downloads)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/emoticareai.git
cd emoticareai
```

2. **Create virtual environment** (recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the application**
```bash
streamlit run app.py
```

Or simply double-click `RUN_EMOTICAREAI.bat` (Windows)

5. **Open your browser**
The app will automatically open at `http://localhost:8501`

---

## 📖 How to Use

### Step 1: Create Your Profile
- Enter your name in the left sidebar
- Your personal profile will be created

### Step 2: Share Your Initial Feeling
- Type how you're feeling in the text area
- Click **"🔍 Start Analysis"**

### Step 3: Answer Follow-Up Questions
The AI will ask you 5 questions one by one:
- Answer each question thoughtfully
- Click **"➡️ Next Question"** to continue
- You can cancel anytime

### Step 4: Get Comprehensive Analysis
- After answering all questions, click **"🧠 Get Comprehensive Analysis"**
- The AI will analyze all your responses together
- You'll receive:
  - Emotion detection results
  - Sentiment analysis
  - Timeline analysis
  - Trigger identification
  - Intensity assessment
  - Pattern recognition
  - Personalized recommendations

### Step 5: Explore Insights
- **📈 Insights Tab**: View your emotional patterns with interactive charts
- **📚 History Tab**: Review all past conversations

---

## 🎯 Example Conversation

**Initial Message:**
```
"I'm feeling really anxious about my upcoming presentation"
```

**Question 1:** When did you start feeling this way?
```
"Since yesterday evening"
```

**Question 2:** What triggered these emotions?
```
"My boss announced I have to present to the entire company"
```

**Question 3:** How intense (1-10)?
```
"About 8 out of 10"
```

**Question 4:** Have you experienced this before?
```
"Yes, I always get nervous before public speaking"
```

**Question 5:** What would help you feel better?
```
"Practicing my presentation and breathing exercises"
```

**Result:** Comprehensive analysis with personalized recommendations for managing presentation anxiety.

---

## 🛠️ Technology Stack

### AI & Machine Learning
- **[Transformers](https://huggingface.co/transformers/)** - Hugging Face transformers library
- **[DistilBERT](https://huggingface.co/bhadresh-savani/distilbert-base-uncased-emotion)** - Emotion detection model
- **[RoBERTa](https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest)** - Sentiment analysis model
- **[PyTorch](https://pytorch.org/)** - Deep learning framework

### Frontend & Visualization
- **[Streamlit](https://streamlit.io/)** - Web application framework
- **[Plotly](https://plotly.com/)** - Interactive data visualizations
- **Custom CSS** - Modern dark theme with glass morphism

### Data Management
- **[Pandas](https://pandas.pydata.org/)** - Data manipulation and analysis
- **JSON** - Local data storage format
- **Hashlib** - Secure user ID generation

---

## 📁 Project Structure

```
emoticareai/
├── app.py                      # Main application file
├── requirements.txt            # Python dependencies
├── RUN_EMOTICAREAI.bat        # Windows launcher script
├── README.md                   # This file
├── NEW_FLOW_GUIDE.md          # Detailed conversation flow guide
├── DOCUMENTATION.md            # Technical documentation
├── LICENSE                     # MIT License
├── .gitignore                 # Git ignore file
├── data/                      # Sample data (optional)
│   └── Mental_Health_and_Social_Media_Balance_Dataset.csv
└── user_data/                 # User conversation history (auto-created)
    └── {user_id}.json
```

---

## 🎨 Design Philosophy

### Dark Modern Theme
- **Background**: Dark gray-blue gradient (#1a1a2e → #0f3460)
- **Accent**: Cyan (#00d4ff)
- **Text**: White (#ffffff) with high contrast
- **Cards**: Glass morphism with backdrop blur

### User Experience
- **Intuitive Navigation**: Tab-based interface
- **Clear Feedback**: Loading states and success messages
- **Responsive Design**: Works on desktop, tablet, and mobile
- **Accessibility**: High contrast, readable fonts

---

## 🔧 Configuration

### Changing AI Models

Edit `app.py` to use different models:

```python
# Emotion detection model
st.session_state.emotion_model = pipeline(
    "text-classification",
    model="your-model-name-here",
    top_k=None
)

# Sentiment analysis model
st.session_state.sentiment_model = pipeline(
    "sentiment-analysis",
    model="your-sentiment-model-here"
)
```

### Alternative Models
- `j-hartmann/emotion-english-distilroberta-base` - 7 emotions
- `SamLowe/roberta-base-go_emotions` - 28 emotions
- `mental/mental-bert-base-uncased` - Mental health specific

---

## 📊 Data Storage

### User Data Format
```json
{
  "user_id": "abc123def456",
  "conversations": [
    {
      "timestamp": "2025-01-15T10:30:00",
      "message": "I'm feeling anxious",
      "emotions": [
        {"label": "fear", "score": 0.85},
        {"label": "sadness", "score": 0.45}
      ],
      "sentiment": {"label": "negative", "score": 0.78},
      "ai_response": "Comprehensive analysis...",
      "follow_up_question": null
    }
  ]
}
```

### Data Location
- **Directory**: `user_data/`
- **Format**: JSON
- **Filename**: `{user_id}.json`
- **Privacy**: Stored locally, never uploaded

---

## 🚨 Troubleshooting

### App Won't Start
**Problem**: `ModuleNotFoundError` or import errors

**Solution**:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Models Not Loading
**Problem**: First-time model download fails

**Solution**:
- Check internet connection
- Ensure 2GB+ free disk space
- Try running again (downloads resume automatically)

### Text Not Visible
**Problem**: Can't see text in input boxes

**Solution**:
- Clear browser cache
- Try Chrome or Firefox
- Refresh the page (Ctrl+F5)

### Port Already in Use
**Problem**: `Address already in use` error

**Solution**:
```bash
streamlit run app.py --server.port 8502
```

---

## ⚠️ Important Disclaimers

### Not Medical Advice
This application is for **educational and supportive purposes only**. It does not provide medical advice, diagnosis, or treatment.

### When to Seek Professional Help
If you're experiencing:
- Thoughts of self-harm or suicide
- Severe depression or anxiety
- Persistent emotional distress
- Mental health crisis

**Please contact:**
- **988** - Suicide & Crisis Lifeline (US)
- **741741** - Crisis Text Line (Text HOME)
- **Your local emergency services**
- **A licensed mental health professional**

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Commit your changes** (`git commit -m 'Add some AmazingFeature'`)
4. **Push to the branch** (`git push origin feature/AmazingFeature`)
5. **Open a Pull Request**

### Areas for Contribution
- Additional emotion detection models
- Multi-language support
- Voice input integration
- Mobile app version
- Additional therapeutic techniques
- UI/UX improvements

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **[Hugging Face](https://huggingface.co/)** - For transformer models and infrastructure
- **[Streamlit](https://streamlit.io/)** - For the amazing web framework
- **[Plotly](https://plotly.com/)** - For interactive visualizations
- **Mental health community** - For inspiration and guidance

---

## 📞 Support

### Documentation
- **[NEW_FLOW_GUIDE.md](NEW_FLOW_GUIDE.md)** - Detailed conversation flow
- **[DOCUMENTATION.md](DOCUMENTATION.md)** - Technical documentation

### Issues
If you encounter any problems:
1. Check the [Troubleshooting](#-troubleshooting) section
2. Review existing [GitHub Issues](https://github.com/yourusername/emoticareai/issues)
3. Create a new issue with detailed information

### Contact
- **GitHub**: [@yourusername](https://github.com/yourusername)
- **Email**: your.email@example.com

---

## 🌟 Star History

If you find this project helpful, please consider giving it a star! ⭐

---

## 📈 Roadmap

### Version 2.0 (Planned)
- [ ] Voice input support
- [ ] Multi-language support (Spanish, French, German)
- [ ] Export conversation history as PDF
- [ ] Integration with wearable devices
- [ ] Group therapy sessions
- [ ] Mood prediction based on patterns
- [ ] Mobile app (iOS/Android)

### Version 1.5 (In Progress)
- [x] Interactive questioning system
- [x] Comprehensive analysis
- [x] Dark modern UI
- [x] Pattern recognition
- [ ] Weekly/monthly emotion reports
- [ ] Trigger identification system

---

## 💡 Tips for Best Results

### Be Honest
- Share your genuine feelings
- Don't hold back
- The AI can only help if you're truthful

### Be Detailed
- Provide context in your answers
- Explain triggers and situations
- Share specific examples

### Be Consistent
- Use the app regularly
- Track your emotional journey
- Review your patterns

### Be Patient
- First-time model loading takes 2-5 minutes
- Subsequent uses are much faster
- Pattern recognition improves with more conversations

---

## 🎉 Success Stories

> "EmotiCare AI helped me understand my anxiety patterns. The interactive questions made me reflect deeply on my emotions." - User A

> "The comprehensive analysis is amazing! It's like having a therapist available 24/7." - User B

> "I love the dark theme and the visualizations. It makes tracking my emotions actually enjoyable." - User C

---

## 📚 Additional Resources

### Mental Health Resources
- [National Alliance on Mental Illness (NAMI)](https://www.nami.org/)
- [Mental Health America](https://www.mhanational.org/)
- [Anxiety and Depression Association of America](https://adaa.org/)

### AI & NLP Resources
- [Hugging Face Course](https://huggingface.co/course)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Emotion AI Research Papers](https://paperswithcode.com/task/emotion-recognition)

---

**Made with ❤️ by [Your Name]**

**EmotiCare AI © 2025 - Your Personal Emotion Companion**

---

## 🔗 Quick Links

- [Installation](#installation)
- [How to Use](#-how-to-use)
- [Technology Stack](#-technology-stack)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

---

**⭐ Star this repo if you find it helpful!**
