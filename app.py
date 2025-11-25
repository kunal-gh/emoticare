"""
EmotiCare AI - Modern Emotion Detection & AI Therapist
Complete Standalone Application with Interactive Questioning
2025 Edition - Dark Modern Design
"""

import streamlit as st
import pandas as pd
import json
import os
from datetime import datetime
from transformers import pipeline
import plotly.graph_objects as go
import plotly.express as px
from collections import defaultdict, Counter
import hashlib

# Page configuration
st.set_page_config(
    page_title="EmotiCare AI",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Modern Dark CSS with Gray Gradient
st.markdown("""
<style>
    /* Dark modern background with gray gradient */
    .stApp {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
    }
    
    /* Main container */
    .main {
        background: transparent;
    }
    
    /* Glass morphism cards */
    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 25px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.2);
        color: #ffffff;
    }
    
    /* Text area styling - DARK with visible text */
    .stTextArea textarea {
        background-color: #2a2a3e !important;
        color: #ffffff !important;
        border: 2px solid #00d4ff !important;
        border-radius: 15px !important;
        padding: 15px !important;
        font-size: 16px !important;
    }
    
    .stTextArea textarea::placeholder {
        color: #888888 !important;
    }
    
    /* Text input styling */
    .stTextInput input {
        background-color: #2a2a3e !important;
        color: #ffffff !important;
        border: 2px solid #00d4ff !important;
        border-radius: 15px !important;
    }
    
    /* Button styling */
    .stButton>button {
        background: linear-gradient(135deg, #00d4ff 0%, #0099cc 100%);
        color: #000000;
        border: none;
        border-radius: 25px;
        padding: 12px 30px;
        font-weight: 700;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 212, 255, 0.3);
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 212, 255, 0.5);
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f3460 0%, #1a1a2e 100%);
    }
    
    /* Metric cards */
    .metric-card {
        background: rgba(0, 212, 255, 0.1);
        border: 2px solid #00d4ff;
        border-radius: 15px;
        padding: 20px;
        text-align: center;
        color: #ffffff;
    }
    
    /* Emotion cards */
    .emotion-card {
        background: rgba(0, 212, 255, 0.15);
        border: 2px solid #00d4ff;
        border-radius: 15px;
        padding: 20px;
        margin: 10px 0;
        text-align: center;
        color: #ffffff;
        transition: all 0.3s ease;
    }
    
    .emotion-card:hover {
        background: rgba(0, 212, 255, 0.25);
        transform: translateY(-5px);
    }
    
    /* Gradient text */
    .gradient-title {
        background: linear-gradient(45deg, #00d4ff, #0099cc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 10px;
    }
    
    /* Tabs styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        color: #ffffff;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: #00d4ff;
        color: #000000;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        background-color: rgba(0, 212, 255, 0.1);
        color: #ffffff;
    }
    
    /* Text styling */
    h1, h2, h3, h4, h5, h6 {
        color: #ffffff !important;
    }
    
    p, label, span {
        color: #e0e0e0 !important;
    }
    
    /* Success/Info messages */
    .stSuccess {
        background-color: rgba(0, 212, 255, 0.2);
        color: #00d4ff;
    }
    
    .stInfo {
        background-color: rgba(0, 212, 255, 0.15);
        color: #00d4ff;
    }
    
    .stWarning {
        background-color: rgba(255, 193, 7, 0.2);
        color: #ffc107;
    }
    
    .stError {
        background-color: rgba(244, 67, 54, 0.2);
        color: #ff6b6b;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'user_id' not in st.session_state:
    st.session_state.user_id = None
if 'conversation_history' not in st.session_state:
    st.session_state.conversation_history = []
if 'emotion_model' not in st.session_state:
    st.session_state.emotion_model = None
if 'sentiment_model' not in st.session_state:
    st.session_state.sentiment_model = None
if 'question_index' not in st.session_state:
    st.session_state.question_index = 0
if 'follow_up_mode' not in st.session_state:
    st.session_state.follow_up_mode = False
if 'current_answers' not in st.session_state:
    st.session_state.current_answers = []
if 'initial_message' not in st.session_state:
    st.session_state.initial_message = ""
if 'questions_asked' not in st.session_state:
    st.session_state.questions_asked = []

# Data directory
DATA_DIR = "user_data"
os.makedirs(DATA_DIR, exist_ok=True)

# Interactive questioning system - Ask these BEFORE evaluation
FOLLOW_UP_QUESTIONS = [
    "When did you start feeling this way?",
    "What triggered these emotions?",
    "How intense would you rate these feelings on a scale of 1-10?",
    "Have you experienced similar feelings before?",
    "What do you think would help you feel better?"
]

def load_emotion_model():
    """Load emotion detection model"""
    if st.session_state.emotion_model is None:
        with st.spinner("🧠 Loading emotion detection model..."):
            try:
                st.session_state.emotion_model = pipeline(
                    "text-classification",
                    model="bhadresh-savani/distilbert-base-uncased-emotion",
                    top_k=None
                )
            except:
                st.session_state.emotion_model = pipeline(
                    "sentiment-analysis",
                    model="distilbert-base-uncased-finetuned-sst-2-english"
                )
    return st.session_state.emotion_model

def load_sentiment_model():
    """Load sentiment analysis model"""
    if st.session_state.sentiment_model is None:
        with st.spinner("💭 Loading sentiment model..."):
            st.session_state.sentiment_model = pipeline(
                "sentiment-analysis",
                model="cardiffnlp/twitter-roberta-base-sentiment-latest"
            )
    return st.session_state.sentiment_model

def get_user_id(username):
    """Generate unique user ID"""
    return hashlib.md5(username.encode()).hexdigest()[:12]

def save_conversation(user_id, message, emotion_data, sentiment_data, ai_response, follow_up_q=None):
    """Save conversation to user's history"""
    filepath = os.path.join(DATA_DIR, f"{user_id}.json")
    
    conversation_entry = {
        "timestamp": datetime.now().isoformat(),
        "message": message,
        "emotions": emotion_data,
        "sentiment": sentiment_data,
        "ai_response": ai_response,
        "follow_up_question": follow_up_q
    }
    
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            data = json.load(f)
    else:
        data = {"user_id": user_id, "conversations": []}
    
    data["conversations"].append(conversation_entry)
    
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)

def load_user_history(user_id):
    """Load user's conversation history"""
    filepath = os.path.join(DATA_DIR, f"{user_id}.json")
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return json.load(f)
    return {"user_id": user_id, "conversations": []}

def analyze_emotion_patterns(conversations):
    """Analyze emotional patterns"""
    if not conversations:
        return None
    
    emotions = []
    sentiments = []
    
    for conv in conversations:
        if conv.get('emotions'):
            top_emotion = max(conv['emotions'], key=lambda x: x['score'])
            emotions.append(top_emotion['label'])
        if conv.get('sentiment'):
            sentiments.append(conv['sentiment']['label'])
    
    return {
        "emotion_distribution": Counter(emotions),
        "sentiment_distribution": Counter(sentiments),
        "total_conversations": len(conversations)
    }

def generate_comprehensive_response(initial_message, answers_dict, emotion_data, sentiment_data, user_patterns):
    """Generate comprehensive AI therapy response based on all answers"""
    
    if emotion_data:
        dominant_emotion = max(emotion_data, key=lambda x: x['score'])
        emotion_label = dominant_emotion['label']
        emotion_score = dominant_emotion['score']
    else:
        emotion_label = "neutral"
        emotion_score = 0.5
    
    # Build comprehensive analysis
    response = f"## 🧠 Comprehensive Emotional Analysis\n\n"
    response += f"Thank you for sharing so openly with me. Based on our conversation, I can see you're experiencing **{emotion_label}** emotions.\n\n"
    
    # Analyze timing
    if "When did you start feeling this way?" in answers_dict:
        timing = answers_dict["When did you start feeling this way?"]
        response += f"### ⏰ Timeline\n"
        response += f"You mentioned these feelings started: *{timing}*\n\n"
    
    # Analyze triggers
    if "What triggered these emotions?" in answers_dict:
        trigger = answers_dict["What triggered these emotions?"]
        response += f"### 🎯 Trigger Analysis\n"
        response += f"The trigger you identified: *{trigger}*\n\n"
    
    # Analyze intensity
    if "How intense would you rate these feelings on a scale of 1-10?" in answers_dict:
        intensity = answers_dict["How intense would you rate these feelings on a scale of 1-10?"]
        response += f"### 📊 Intensity Level\n"
        response += f"You rated the intensity as: *{intensity}*\n\n"
        try:
            intensity_num = float(''.join(filter(str.isdigit, intensity)))
            if intensity_num >= 7:
                response += "⚠️ This is a high intensity level. It's important to address these feelings.\n\n"
            elif intensity_num >= 4:
                response += "This is a moderate intensity. Let's work through this together.\n\n"
        except:
            pass
    
    # Analyze patterns
    if "Have you experienced similar feelings before?" in answers_dict:
        pattern = answers_dict["Have you experienced similar feelings before?"]
        response += f"### 🔄 Pattern Recognition\n"
        response += f"Your experience with similar feelings: *{pattern}*\n\n"
    
    # Analyze coping
    if "What do you think would help you feel better?" in answers_dict:
        coping = answers_dict["What do you think would help you feel better?"]
        response += f"### 💡 Your Insights\n"
        response += f"You believe this would help: *{coping}*\n\n"
    
    # Personalized recommendations based on emotion
    response += f"### 🌟 Personalized Recommendations\n\n"
    
    recommendations = {
        "joy": "- **Savor this moment**: Take time to appreciate what's making you happy\n- **Share your joy**: Connect with loved ones\n- **Journal**: Write down what led to these positive feelings\n- **Practice gratitude**: Reflect on what you're thankful for",
        "sadness": "- **Allow yourself to feel**: It's okay to be sad\n- **Reach out**: Talk to someone you trust\n- **Self-care**: Do something gentle and nurturing for yourself\n- **Professional support**: Consider talking to a therapist if feelings persist",
        "anger": "- **Physical release**: Exercise or physical activity can help\n- **Deep breathing**: Try the 4-7-8 breathing technique\n- **Express safely**: Write in a journal or talk it out\n- **Identify the root**: What's really bothering you beneath the anger?",
        "fear": "- **Ground yourself**: Use the 5-4-3-2-1 sensory technique\n- **Challenge thoughts**: Are your fears based on facts or assumptions?\n- **Take small steps**: Break down what's worrying you\n- **Seek support**: Don't face fears alone",
        "surprise": "- **Process the change**: Give yourself time to adjust\n- **Reflect**: What does this mean for you?\n- **Stay present**: Focus on what you can control\n- **Be flexible**: Adapt to new circumstances",
        "love": "- **Express it**: Share your feelings with others\n- **Nurture connections**: Spend quality time with loved ones\n- **Self-love**: Remember to care for yourself too\n- **Gratitude**: Appreciate the relationships in your life"
    }
    
    response += recommendations.get(emotion_label.lower(), recommendations["sadness"])
    
    # Add pattern insights from history
    if user_patterns and user_patterns['total_conversations'] > 3:
        most_common = user_patterns['emotion_distribution'].most_common(1)
        if most_common:
            response += f"\n\n### 📈 Historical Pattern\n"
            response += f"I've noticed '{most_common[0][0]}' appears frequently in our conversations ({most_common[1]} times). "
            response += "Understanding these patterns can help us work on long-term emotional wellness."
    
    # Professional help reminder for concerning patterns
    if emotion_label.lower() in ['sadness', 'anger', 'fear']:
        try:
            if "How intense would you rate these feelings on a scale of 1-10?" in answers_dict:
                intensity_str = answers_dict["How intense would you rate these feelings on a scale of 1-10?"]
                intensity_num = float(''.join(filter(str.isdigit, intensity_str)))
                if intensity_num >= 7:
                    response += "\n\n### ⚠️ Important Note\n"
                    response += "Given the intensity of your feelings, I strongly encourage you to reach out to a licensed mental health professional. "
                    response += "They can provide more comprehensive support than I can offer."
        except:
            pass
    
    return response

# Main App
def main():
    # Header
    st.markdown('<div class="gradient-title">🧠 EmotiCare AI</div>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; color: #00d4ff; font-size: 1.1rem;">Your Personal Emotion Companion & AI Therapist</p>', unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.markdown("### 👤 User Profile")
        username = st.text_input("Enter your name:", key="username_input", placeholder="Your name here")
        
        if username:
            user_id = get_user_id(username)
            st.session_state.user_id = user_id
            st.success(f"Welcome, {username}! 👋")
            
            user_data = load_user_history(user_id)
            st.session_state.conversation_history = user_data.get('conversations', [])
            
            if st.session_state.conversation_history:
                st.markdown("---")
                st.markdown("### 📊 Your Stats")
                st.metric("Total Conversations", len(st.session_state.conversation_history))
                
                patterns = analyze_emotion_patterns(st.session_state.conversation_history)
                if patterns:
                    most_common = patterns['emotion_distribution'].most_common(1)
                    if most_common:
                        st.metric("Most Common Emotion", most_common[0][0].title())
        else:
            st.info("👈 Enter your name to begin")
    
    if st.session_state.user_id:
        # Tabs
        tab1, tab2, tab3 = st.tabs(["💬 Chat", "📈 Insights", "📚 History"])
        
        with tab1:
            st.markdown("### 💭 Share Your Thoughts")
            
            # Check if we're in questioning mode
            if not st.session_state.follow_up_mode:
                # Initial message input
                user_message = st.text_area(
                    "How are you feeling today?",
                    height=150,
                    placeholder="Type your thoughts, feelings, or what's on your mind... (text will be visible)",
                    key="chat_input"
                )
                
                col1, col2 = st.columns([1, 1])
                with col1:
                    start_btn = st.button("🔍 Start Analysis", use_container_width=True)
                with col2:
                    clear_btn = st.button("🗑️ Clear", use_container_width=True)
                
                if clear_btn:
                    st.session_state.follow_up_mode = False
                    st.session_state.current_answers = []
                    st.session_state.initial_message = ""
                    st.session_state.questions_asked = []
                    st.session_state.question_index = 0
                    st.rerun()
                
                if start_btn and user_message:
                    st.session_state.initial_message = user_message
                    st.session_state.follow_up_mode = True
                    st.session_state.current_answers = []
                    st.session_state.questions_asked = []
                    st.session_state.question_index = 0
                    st.rerun()
            
            else:
                # Show initial message
                st.markdown("### 📝 Your Initial Message")
                st.markdown(f"""
                <div class="glass-card">
                    <p>{st.session_state.initial_message}</p>
                </div>
                """, unsafe_allow_html=True)
                
                st.markdown("---")
                
                # Ask follow-up questions one by one
                if st.session_state.question_index < len(FOLLOW_UP_QUESTIONS):
                    current_question = FOLLOW_UP_QUESTIONS[st.session_state.question_index]
                    
                    st.markdown(f"### ❓ Question {st.session_state.question_index + 1} of {len(FOLLOW_UP_QUESTIONS)}")
                    st.markdown(f"""
                    <div class="glass-card">
                        <h4>{current_question}</h4>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    answer = st.text_area(
                        "Your answer:",
                        height=100,
                        placeholder="Type your answer here...",
                        key=f"answer_{st.session_state.question_index}"
                    )
                    
                    col1, col2 = st.columns([1, 1])
                    with col1:
                        next_btn = st.button("➡️ Next Question", use_container_width=True)
                    with col2:
                        cancel_btn = st.button("❌ Cancel", use_container_width=True)
                    
                    if cancel_btn:
                        st.session_state.follow_up_mode = False
                        st.session_state.current_answers = []
                        st.session_state.initial_message = ""
                        st.session_state.questions_asked = []
                        st.session_state.question_index = 0
                        st.rerun()
                    
                    if next_btn and answer:
                        st.session_state.current_answers.append(answer)
                        st.session_state.questions_asked.append(current_question)
                        st.session_state.question_index += 1
                        st.rerun()
                    elif next_btn and not answer:
                        st.warning("Please provide an answer before continuing.")
                
                else:
                    # All questions answered - now analyze
                    st.markdown("### ✅ All Questions Answered!")
                    st.markdown("Click below to get your comprehensive analysis...")
                    
                    if st.button("🧠 Get Comprehensive Analysis", use_container_width=True):
                        with st.spinner("🧠 Analyzing all your responses..."):
                            emotion_model = load_emotion_model()
                            sentiment_model = load_sentiment_model()
                            
                            # Combine all text for analysis
                            full_text = st.session_state.initial_message + " " + " ".join(st.session_state.current_answers)
                            
                            emotion_results = emotion_model(full_text)[0]
                            sentiment_results = sentiment_model(full_text)[0]
                            
                            patterns = analyze_emotion_patterns(st.session_state.conversation_history)
                            
                            # Create answers dictionary
                            answers_dict = {}
                            for q, a in zip(st.session_state.questions_asked, st.session_state.current_answers):
                                answers_dict[q] = a
                            
                            # Generate comprehensive response
                            ai_response = generate_comprehensive_response(
                                st.session_state.initial_message,
                                answers_dict,
                                emotion_results,
                                sentiment_results,
                                patterns
                            )
                            
                            # Save conversation
                            save_conversation(
                                st.session_state.user_id,
                                st.session_state.initial_message,
                                emotion_results,
                                sentiment_results,
                                ai_response,
                                None
                            )
                            
                            # Display results
                            st.markdown("---")
                            st.markdown("### 🎭 Emotion Analysis")
                            
                            cols = st.columns(len(emotion_results))
                            for col, emotion in zip(cols, emotion_results):
                                with col:
                                    st.markdown(f"""
                                    <div class="emotion-card">
                                        <h4>{emotion['label'].title()}</h4>
                                        <h2>{emotion['score']:.0%}</h2>
                                    </div>
                                    """, unsafe_allow_html=True)
                            
                            st.markdown("### 💭 Overall Sentiment")
                            sentiment_color = "#00ff00" if sentiment_results['label'] == 'positive' else "#ff6b6b"
                            st.markdown(f"<h3 style='color: {sentiment_color};'>{sentiment_results['label'].upper()} ({sentiment_results['score']:.0%})</h3>", unsafe_allow_html=True)
                            
                            st.markdown("---")
                            st.markdown("### 🤖 Comprehensive AI Analysis")
                            st.markdown(ai_response)
                            
                            # Reset for next conversation
                            if st.button("🔄 Start New Conversation"):
                                st.session_state.follow_up_mode = False
                                st.session_state.current_answers = []
                                st.session_state.initial_message = ""
                                st.session_state.questions_asked = []
                                st.session_state.question_index = 0
                                st.rerun()
        
        with tab2:
            st.markdown("### 📊 Your Emotional Patterns")
            
            if st.session_state.conversation_history:
                patterns = analyze_emotion_patterns(st.session_state.conversation_history)
                
                if patterns:
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("#### Emotion Distribution")
                        emotion_df = pd.DataFrame(
                            list(patterns['emotion_distribution'].items()),
                            columns=['Emotion', 'Count']
                        )
                        fig = px.pie(
                            emotion_df,
                            values='Count',
                            names='Emotion',
                            color_discrete_sequence=px.colors.qualitative.Set3
                        )
                        fig.update_layout(
                            paper_bgcolor='rgba(0,0,0,0)',
                            plot_bgcolor='rgba(0,0,0,0)',
                            font=dict(color='#ffffff')
                        )
                        st.plotly_chart(fig, use_container_width=True)
                    
                    with col2:
                        st.markdown("#### Sentiment Trends")
                        sentiment_df = pd.DataFrame(
                            list(patterns['sentiment_distribution'].items()),
                            columns=['Sentiment', 'Count']
                        )
                        fig = px.bar(
                            sentiment_df,
                            x='Sentiment',
                            y='Count',
                            color='Sentiment',
                            color_discrete_map={
                                'positive': '#00ff00',
                                'negative': '#ff6b6b',
                                'neutral': '#888888'
                            }
                        )
                        fig.update_layout(
                            paper_bgcolor='rgba(0,0,0,0)',
                            plot_bgcolor='rgba(0,0,0,0)',
                            font=dict(color='#ffffff')
                        )
                        st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("Start chatting to see your patterns!")
        
        with tab3:
            st.markdown("### 📚 Conversation History")
            
            if st.session_state.conversation_history:
                for idx, conv in enumerate(reversed(st.session_state.conversation_history[-10:])):
                    timestamp = datetime.fromisoformat(conv['timestamp']).strftime('%B %d, %Y at %I:%M %p')
                    with st.expander(f"💬 {timestamp}"):
                        st.markdown(f"**Your Message:** {conv['message']}")
                        if conv.get('emotions'):
                            top_emotion = max(conv['emotions'], key=lambda x: x['score'])
                            st.markdown(f"**Emotion:** {top_emotion['label'].title()} ({top_emotion['score']:.0%})")
                        st.markdown(f"**AI Response:** {conv['ai_response']}")
                        if conv.get('follow_up_question'):
                            st.markdown(f"**Follow-up Question:** {conv['follow_up_question']}")
            else:
                st.info("No conversations yet!")
    
    else:
        st.markdown("""
        <div style='text-align: center; padding: 50px; color: #00d4ff;'>
            <h2>Welcome to EmotiCare AI 🌟</h2>
            <p style='font-size: 1.1rem;'>Your personal AI companion for emotional wellness</p>
            <br>
            <h3>Features:</h3>
            <ul style='list-style: none; font-size: 1rem; color: #e0e0e0;'>
                <li>🎭 Advanced emotion detection</li>
                <li>💬 Interactive questioning system</li>
                <li>📊 Track emotional patterns</li>
                <li>🧠 AI-powered insights</li>
                <li>🔒 Private & secure</li>
            </ul>
            <br>
            <p><strong>👈 Enter your name in the sidebar to begin</strong></p>
        </div>
        """, unsafe_allow_html=True)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #888888; padding: 20px;'>
        <p>⚠️ This is an AI assistant, not a replacement for professional mental health care.</p>
        <p>Made with ❤️ • EmotiCare AI 2025</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
