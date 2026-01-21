import streamlit as st
from transformers import pipeline
from config import ModelConfig
from preprocess import chunk_text

@st.cache_resource
def load_model():
    """
    Loads the summarization pipeline. Cached to avoid reloading.
    Uses the default model from config.
    """
    try:
        summarizer = pipeline("summarization", model=ModelConfig.DEFAULT_MODEL)
        return summarizer
    except Exception as e:
        st.error(f"Error loading model: {e}")
        return None

def summarize_text(text: str, max_length: int, min_length: int) -> str:
    """
    Summarizes the input text using the configured model.
    Handles long text by chunking.
    """
    summarizer = load_model()
    if not summarizer:
        return "Model could not be loaded."

    # Chunk text using sentence-aware splitting
    chunks = chunk_text(text, max_chunk_size=1024) 
    
    summaries = []
    for chunk in chunks:
        try:
            # Adjust max_length for chunks to avoid errors if chunk is small
            chunk_len = len(chunk.split())
            current_max = min(max_length, max(int(chunk_len * 0.8), min_length + 10))
            
            output = summarizer(
                chunk, 
                max_length=current_max, 
                min_length=min_length, 
                do_sample=ModelConfig.DO_SAMPLE
            )
            summaries.append(output[0]['summary_text'])
        except Exception as e:
            summaries.append(f"[Error summarizing chunk: {e}]")
            
    return " ".join(summaries)
