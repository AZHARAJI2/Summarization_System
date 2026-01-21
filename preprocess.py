import re

def clean_text(text: str) -> str:
    """
    Cleans the input text by removing HTML tags, special characters, 
    and normalizing whitespace.
    """
    # Remove HTML tags
    text = re.sub(r'<.*?>', '', text)
    
    # Remove special characters (keep basic punctuation)
    text = re.sub(r'[^a-zA-Z0-9\s.,!?-]', '', text)
    
    # Normalize whitespace
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text

def chunk_text(text: str, max_chunk_size: int = 1000) -> list[str]:
    """
    Splits long text into smaller chunks using sentence boundaries.
    This prevents cutting sentences in half, improving summary quality.
    """
    # Split by sentence-ending punctuation followed by space
    sentences = re.split(r'(?<=[.!?])\s+', text)
    
    chunks = []
    current_chunk = []
    current_length = 0
    
    for sentence in sentences:
        sentence_len = len(sentence)
        
        # If single sentence exceeds max, add current chunk and start fresh
        if sentence_len > max_chunk_size:
            if current_chunk:
                chunks.append(" ".join(current_chunk))
            chunks.append(sentence[:max_chunk_size])  # Truncate if needed
            current_chunk = []
            current_length = 0
        elif current_length + sentence_len + 1 > max_chunk_size:
            # Chunk is full, start a new one
            chunks.append(" ".join(current_chunk))
            current_chunk = [sentence]
            current_length = sentence_len
        else:
            current_chunk.append(sentence)
            current_length += sentence_len + 1
            
    if current_chunk:
        chunks.append(" ".join(current_chunk))
        
    return chunks if chunks else [text]
