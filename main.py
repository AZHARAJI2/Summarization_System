import streamlit as st
from config import ModelConfig
from summarizer import summarize_text
from preprocess import clean_text

# Page Configuration
st.set_page_config(
    page_title="Professional Text Summarizer",
    page_icon="📝",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stTextArea textarea {
        font-size: 16px;
        border-radius: 10px;
    }
    .stButton button {
        width: 100%;
        background: linear-gradient(90deg, #FF4B4B 0%, #FF6B6B 100%);
        color: white;
        font-weight: bold;
        border-radius: 10px;
        padding: 0.75rem;
        font-size: 18px;
        border: none;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .stButton button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(255, 75, 75, 0.4);
    }
    .summary-box {
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
        padding: 24px;
        border-radius: 12px;
        border-left: 5px solid #FF4B4B;
        margin-top: 20px;
        font-size: 16px;
        line-height: 1.6;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }
    .stats-container {
        display: flex;
        gap: 20px;
        margin: 15px 0;
    }
    .stat-box {
        background: #f8f9fa;
        padding: 10px 20px;
        border-radius: 8px;
        text-align: center;
    }
    .stat-value {
        font-size: 24px;
        font-weight: bold;
        color: #FF4B4B;
    }
    .stat-label {
        font-size: 12px;
        color: #666;
    }
    </style>
    """, unsafe_allow_html=True)

# Main Content
st.title("📝 Text Summarizer")
st.markdown("Generate high-quality summaries from long texts using AI.")

# Input Area
input_text = st.text_area(
    "Enter your text here:",
    height=250,
    placeholder="Paste your article, report, or document content here..."
)

# Word count display
if input_text:
    word_count = len(input_text.split())
    st.caption(f"📊 Word Count: **{word_count}** words")

# Advanced Settings in expander
with st.expander("⚙️ Advanced Settings"):
    col1, col2 = st.columns(2)
    with col1:
        summary_length = st.slider(
            "Max Summary Length",
            min_value=30,
            max_value=500,
            value=ModelConfig.MAX_LENGTH,
            step=10
        )
    with col2:
        min_summary_length = st.slider(
            "Min Summary Length",
            min_value=10,
            max_value=200,
            value=ModelConfig.MIN_LENGTH,
            step=10
        )

# Session State for History
if 'history' not in st.session_state:
    st.session_state.history = []

# Summarize Button
if st.button("✨ Generate Summary"):
    if not input_text:
        st.warning("Please enter some text to summarize.")
    elif len(input_text.split()) < 20:
        st.warning("Text is too short for summarization. Please enter at least 20 words.")
    else:
        with st.spinner("🔄 Analyzing text and generating summary..."):
            # Preprocess
            cleaned_text = clean_text(input_text)
            
            # Summarize
            summary = summarize_text(cleaned_text, summary_length, min_summary_length)
            
            # Display Result
            st.success("✅ Summary Generated Successfully!")
            
            # Stats
            summary_word_count = len(summary.split())
            compression = round((1 - summary_word_count / word_count) * 100, 1)
            
            st.markdown(f"""
            <div class="stats-container">
                <div class="stat-box">
                    <div class="stat-value">{summary_word_count}</div>
                    <div class="stat-label">Summary Words</div>
                </div>
                <div class="stat-box">
                    <div class="stat-value">{compression}%</div>
                    <div class="stat-label">Compression</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            st.markdown("### 📄 Summary")
            st.markdown(f'<div class="summary-box">{summary}</div>', unsafe_allow_html=True)
            
            # Save to history
            st.session_state.history.append({
                "input": input_text[:50] + "...",
                "summary": summary
            })

# History Section
if st.session_state.history:
    with st.expander("📜 View History"):
        for i, item in enumerate(reversed(st.session_state.history)):
            st.markdown(f"**{len(st.session_state.history) - i}.** {item['input']}")
            st.code(item['summary'])
            st.divider()

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit & Transformers")
