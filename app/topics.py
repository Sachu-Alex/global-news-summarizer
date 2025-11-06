"""
News Topic Clustering Module
============================

This module handles clustering similar news headlines into topic groups.
It supports both advanced semantic clustering using sentence transformers
and a fallback simple clustering method based on word similarity.

Features:
- Semantic similarity using sentence transformers (if available)
- Fallback to simple word/character-based similarity
- Configurable similarity thresholds
- Robust error handling

Dependencies:
- sentence_transformers (optional): For advanced semantic clustering
- difflib: For character-based similarity
- re: For text processing

Author: Global News Tracker
"""

import re
from collections import Counter
from difflib import SequenceMatcher

# Try to import sentence_transformers, fall back to simple clustering if not available
try:
    from sentence_transformers import SentenceTransformer, util
    # Load a lightweight, efficient model for semantic similarity
    model = SentenceTransformer("all-MiniLM-L6-v2")
    SENTENCE_TRANSFORMERS_AVAILABLE = True
except ImportError as e:
    print(f"Warning: Sentence Transformers not available ({e}). Using simple clustering.")
    SENTENCE_TRANSFORMERS_AVAILABLE = False
    model = None


def simple_similarity(text1, text2):
    """
    Calculate similarity between two text strings using word and character matching.
    
    This function provides a fallback similarity method when advanced NLP models
    are not available. It combines word-level and character-level similarity
    for a reasonably accurate similarity score.
    
    Args:
        text1 (str): First text string to compare
        text2 (str): Second text string to compare
        
    Returns:
        float: Similarity score between 0.0 (no similarity) and 1.0 (identical)
        
    Example:
        >>> similarity = simple_similarity("Apple launches new iPhone", "Apple unveils latest iPhone")
        >>> print(f"Similarity: {similarity:.2f}")
    """
    # Extract words using regex, convert to lowercase for case-insensitive comparison
    words1 = set(re.findall(r'\b\w+\b', text1.lower()))
    words2 = set(re.findall(r'\b\w+\b', text2.lower()))
    
    # Handle empty text cases
    if not words1 or not words2:
        return 0.0
    
    # Calculate word-level similarity (Jaccard similarity)
    # Intersection over union of word sets
    word_similarity = len(words1.intersection(words2)) / len(words1.union(words2))
    
    # Calculate character-level similarity using sequence matching
    char_similarity = SequenceMatcher(None, text1.lower(), text2.lower()).ratio()
    
    # Combine both similarities with weighted average
    # Word similarity is more important for topic clustering
    return 0.7 * word_similarity + 0.3 * char_similarity


def simple_cluster_headlines(headlines, threshold=0.3):
    """
    Group headlines into clusters using simple word/character similarity.
    
    This clustering method groups headlines that share significant word overlap
    or character similarity. It's used as a fallback when advanced NLP models
    are unavailable.
    
    Args:
        headlines (list): List of headline strings to cluster
        threshold (float): Minimum similarity score for grouping (0.0-1.0)
        
    Returns:
        list: List of clusters, where each cluster is a list of similar headlines
        
    Algorithm:
        1. For each unprocessed headline, start a new cluster
        2. Compare it with all remaining headlines
        3. Add similar headlines (above threshold) to the same cluster
        4. Mark all clustered headlines as processed
    """
    clusters = []
    used = set()  # Track headlines already assigned to clusters

    for i in range(len(headlines)):
        if i in used:
            continue
            
        # Start a new cluster with current headline
        group = [headlines[i]]
        used.add(i)
        
        # Find similar headlines to add to this cluster
        for j in range(i + 1, len(headlines)):
            if j not in used:
                similarity = simple_similarity(headlines[i], headlines[j])
                if similarity > threshold:
                    group.append(headlines[j])
                    used.add(j)
                    
        clusters.append(group)

    return clusters


def cluster_headlines(headlines, threshold=0.7):
    """
    Group similar headlines into topic clusters using the best available method.
    
    This is the main clustering function that automatically selects between
    advanced semantic clustering (if sentence transformers are available) or
    simple similarity-based clustering as a fallback.
    
    Args:
        headlines (list): List of headline strings to cluster
        threshold (float): Similarity threshold for semantic clustering (0.7 default)
                          For simple clustering, a lower threshold (0.3) is used
                          
    Returns:
        list: List of clusters, where each cluster is a list of similar headlines
        
    Example:
        >>> headlines = [
        ...     "Apple releases new iPhone 15",
        ...     "Apple unveils latest iPhone model",
        ...     "Tesla stock rises after earnings",
        ...     "Tesla shares surge following report"
        ... ]
        >>> clusters = cluster_headlines(headlines)
        >>> print(f"Found {len(clusters)} topic clusters")
    """
    # Try advanced semantic clustering first
    if SENTENCE_TRANSFORMERS_AVAILABLE and model is not None:
        try:
            # Generate semantic embeddings for all headlines
            embeddings = model.encode(headlines, convert_to_tensor=True)
            clusters = []
            used = set()

            # Group headlines based on cosine similarity of embeddings
            for i in range(len(headlines)):
                if i in used:
                    continue
                    
                # Start new cluster
                group = [headlines[i]]
                used.add(i)
                
                # Find semantically similar headlines
                for j in range(i + 1, len(headlines)):
                    if j not in used:
                        # Calculate cosine similarity between embeddings
                        similarity = util.cos_sim(embeddings[i], embeddings[j]).item()
                        if similarity > threshold:
                            group.append(headlines[j])
                            used.add(j)
                            
                clusters.append(group)

            return clusters
            
        except Exception as e:
            print(f"Warning: Sentence Transformers failed ({e}). Falling back to simple clustering.")
            # Fall through to simple clustering
    
    # Use simple clustering as fallback
    return simple_cluster_headlines(headlines, threshold=0.3)