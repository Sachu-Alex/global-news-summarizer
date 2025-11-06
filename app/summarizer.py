"""
News Summarization Module
========================

This module handles generating concise summaries for clusters of related news headlines.
It supports both advanced AI-powered summarization using transformers and a fallback
extractive summarization method.

Features:
- AI-powered abstractive summarization using BART model (if available)
- Fallback extractive summarization based on word frequency
- Dynamic summary length based on input content
- Robust error handling and graceful degradation

Dependencies:
- transformers (optional): For advanced AI summarization using BART
- warnings: For suppressing unnecessary warnings
- re: For text processing
- collections.Counter: For word frequency analysis

Author: Global News Tracker
"""

import warnings
import re
from collections import Counter

# Suppress specific user warnings that may clutter output
warnings.filterwarnings("ignore", category=UserWarning)

# Try to import transformers for advanced summarization
try:
    from transformers import pipeline
    # Initialize BART model for abstractive summarization
    # BART is specifically trained for summarization tasks
    summarizer = pipeline("summarization", model="facebook/bart-large-cnn")
    TRANSFORMERS_AVAILABLE = True
except ImportError as e:
    print(f"Warning: Transformers not available ({e}). Using simple summarization.")
    TRANSFORMERS_AVAILABLE = False
    summarizer = None


def simple_summarize_topic(cluster):
    """
    Generate a simple extractive summary from a cluster of headlines.
    
    This fallback method creates summaries by selecting the most important
    sentences based on word frequency and position. It's used when advanced
    AI models are not available.
    
    Args:
        cluster (list): List of related headlines to summarize
        
    Returns:
        str: A concise summary combining the most important information
        
    Algorithm:
        1. Combine all headlines into a single text
        2. Split text into individual sentences
        3. Calculate word frequency across all text
        4. Score sentences based on word frequency and position
        5. Select top-scoring sentences for the summary
        
    Example:
        >>> cluster = [
        ...     "Apple announces new iPhone with advanced camera",
        ...     "Apple unveils latest iPhone featuring improved photography",
        ...     "New Apple iPhone includes enhanced camera technology"
        ... ]
        >>> summary = simple_summarize_topic(cluster)
        >>> print(summary)
    """
    # Combine all headlines in the cluster
    text = " ".join(cluster)
    
    # Split into individual sentences using punctuation
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    # For very short text, return as-is
    if len(sentences) <= 3:
        return text
    
    # Calculate word frequency for scoring
    words = re.findall(r'\b\w+\b', text.lower())
    word_freq = Counter(words)
    
    # Score each sentence based on content quality
    sentence_scores = []
    for i, sentence in enumerate(sentences):
        sentence_words = re.findall(r'\b\w+\b', sentence.lower())
        
        # Base score from word frequencies
        score = sum(word_freq[word] for word in sentence_words)
        
        # Boost score for sentences at the beginning (often more important)
        if i < len(sentences) // 3:
            score *= 1.2
            
        sentence_scores.append((score, sentence))
    
    # Select the best sentences for the summary
    sentence_scores.sort(reverse=True)
    num_sentences = min(3, len(sentences) // 2)  # Take top sentences, max 3
    selected_sentences = [sent for _, sent in sentence_scores[:num_sentences]]
    
    return ". ".join(selected_sentences) + "."


def summarize_topic(cluster):
    """
    Generate a concise summary for a cluster of related headlines.
    
    This is the main summarization function that automatically chooses between
    advanced AI-powered summarization (if available) or simple extractive
    summarization as a fallback.
    
    Args:
        cluster (list): List of related headlines/articles to summarize
        
    Returns:
        str: A concise, coherent summary of the news topic
        
    Example:
        >>> headlines = [
        ...     "Tesla stock surges after earnings beat",
        ...     "Tesla shares rise following quarterly report",
        ...     "Tesla stock jumps on strong earnings"
        ... ]
        >>> summary = summarize_topic(headlines)
        >>> print(summary)
        
    Note:
        The function dynamically adjusts summary length based on input content
        and handles errors gracefully by falling back to simpler methods.
    """
    # Try advanced AI summarization first
    if TRANSFORMERS_AVAILABLE and summarizer is not None:
        try:
            # Prepare input text
            text = " ".join(cluster)
            input_len = len(text.split())

            # Calculate appropriate summary length
            # Longer input gets longer summary, but with reasonable limits
            max_len = min(150, max(30, input_len + 10))

            # Generate abstractive summary using BART model
            result = summarizer(
                text,
                max_length=max_len,      # Maximum summary length
                min_length=15,           # Minimum summary length
                do_sample=False          # Use deterministic generation
            )

            return result[0]["summary_text"]
            
        except Exception as e:
            print(f"Warning: Transformers failed ({e}). Falling back to simple summarization.")
            # Fall through to simple summarization
    
    # Use simple extractive summarization as fallback
    return simple_summarize_topic(cluster)