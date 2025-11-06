import warnings
import re
from collections import Counter

# Suppress specific user warnings
warnings.filterwarnings("ignore", category=UserWarning)

# Try to import transformers, fall back to simple summarization if PyTorch issues
try:
    from transformers import pipeline
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    TRANSFORMERS_AVAILABLE = True
except ImportError as e:
    print(f"Warning: Transformers not available ({e}). Using simple summarization.")
    TRANSFORMERS_AVAILABLE = False
    summarizer = None

def simple_summarize_topic(cluster):
    """Simple extractive summarization when transformers is not available"""
    text = " ".join(cluster)
    
    # Split into sentences
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    if len(sentences) <= 3:
        return text
    
    # Simple scoring based on word frequency and position
    words = re.findall(r'\b\w+\b', text.lower())
    word_freq = Counter(words)
    
    # Score sentences
    sentence_scores = []
    for i, sentence in enumerate(sentences):
        sentence_words = re.findall(r'\b\w+\b', sentence.lower())
        score = sum(word_freq[word] for word in sentence_words)
        # Bonus for sentences at the beginning
        if i < len(sentences) // 3:
            score *= 1.2
        sentence_scores.append((score, sentence))
    
    # Select top sentences
    sentence_scores.sort(reverse=True)
    num_sentences = min(3, len(sentences) // 2)
    selected_sentences = [sent for _, sent in sentence_scores[:num_sentences]]
    
    return ". ".join(selected_sentences) + "."

def summarize_topic(cluster):
    if TRANSFORMERS_AVAILABLE and summarizer is not None:
        try:
            text = " ".join(cluster)
            input_len = len(text.split())

            # Dynamic but safe length
            max_len = min(150, max(30, input_len + 10))

            result = summarizer(
                text,
                max_length=max_len,
                min_length=15,
                do_sample=False
            )

            return result[0]["summary_text"]
        except Exception as e:
            print(f"Warning: Transformers failed ({e}). Falling back to simple summarization.")
            return simple_summarize_topic(cluster)
    else:
        return simple_summarize_topic(cluster)
