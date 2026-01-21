# 📝 Professional Streamlit Text Summarizer

A modern, professional web application for intelligent text summarization using Streamlit and HuggingFace Transformers.

## 🚀 Features

- **Advanced NLP Models**: Choose between T5, BART, and Pegasus for high-quality summaries.
- **Smart Preprocessing**: Automatically cleans text and handles long documents via chunking.
- **Customizable Settings**: Adjust summary length and minimum token count.
- **Professional UI**: Clean, responsive design with dark/light mode support.
- **History Tracking**: Keeps a session-based history of your summaries.

## 🛠️ Installation

1. **Clone the repository** (or download the files):
   ```bash
   git clone <repository-url>
   cd <repository-folder>
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ How to Run

Run the Streamlit app using the following command:

```bash
streamlit run app/main.py
```

The app will open in your default web browser at `http://localhost:8501`.

## 🧠 How it Works

1. **Input**: You paste your long text into the input area.
2. **Preprocessing**: The app cleans the text (removes HTML, special chars) and splits it into manageable chunks if it's too long for the model.
3. **Summarization**: The selected HuggingFace model processes each chunk and generates a concise summary.
4. **Output**: The final summary is displayed with options to copy or view history.

## 📂 Project Structure

```
/app
    ├── main.py          # Streamlit UI entry point
    ├── summarizer.py    # Model loading and summarization logic
    ├── preprocess.py    # Text cleaning and chunking utilities
    ├── config.py        # Configuration settings
requirements.txt         # Project dependencies
README.md                # Documentation
```

## 📦 Dependencies

- `streamlit`
- `transformers`
- `sentencepiece`
- `torch`
- `regex`

---
Built with ❤️ using Streamlit & Transformers
