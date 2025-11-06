import re
from collections import Counter
from difflib import SequenceMatcher

# Try to import sentence_transformers, fall back to simple clustering if PyTorch issues
try:
    from sentence_transformers import SentenceTransformer, util
    model = SentenceTransformer("all-MiniLM-L6-v2")
    SENTENCE_TRANSFORMERS_AVAILABLE = True
except ImportError as e:
    print(f"Warning: Sentence Transformers not available ({e}). Using simple clustering.")
    SENTENCE_TRANSFORMERS_AVAILABLE = False
    model = None

def simple_similarity(text1, text2):
    """Simple similarity based on common words and character similarity"""
    # Word-based similarity
    words1 = set(re.findall(r'\b\w+\b', text1.lower()))
    words2 = set(re.findall(r'\b\w+\b', text2.lower()))
    
    if not words1 or not words2:
        return 0.0
    
    word_similarity = len(words1.intersection(words2)) / len(words1.union(words2))
    
    # Character-based similarity
    char_similarity = SequenceMatcher(None, text1.lower(), text2.lower()).ratio()
    
    # Weighted combination
    return 0.7 * word_similarity + 0.3 * char_similarity

def simple_cluster_headlines(headlines, threshold=0.3):
    """Simple clustering based on word and character similarity"""
    clusters = []
    used = set()

    for i in range(len(headlines)):
        if i in used:
            continue
        group = [headlines[i]]
        used.add(i)
        for j in range(i + 1, len(headlines)):
            if j not in used:
                similarity = simple_similarity(headlines[i], headlines[j])
                if similarity > threshold:
                    group.append(headlines[j])
                    used.add(j)
        clusters.append(group)

    return clusters

def cluster_headlines(headlines, threshold=0.7):
    if SENTENCE_TRANSFORMERS_AVAILABLE and model is not None:
        try:
            embeddings = model.encode(headlines, convert_to_tensor=True)
            clusters = []
            used = set()

            for i in range(len(headlines)):
                if i in used:
                    continue
                group = [headlines[i]]
                used.add(i)
                for j in range(i + 1, len(headlines)):
                    if j not in used:
                        similarity = util.cos_sim(embeddings[i], embeddings[j]).item()
                        if similarity > threshold:
                            group.append(headlines[j])
                            used.add(j)
                clusters.append(group)

            return clusters
        except Exception as e:
            print(f"Warning: Sentence Transformers failed ({e}). Falling back to simple clustering.")
            return simple_cluster_headlines(headlines, threshold=0.3)
    else:
        return simple_cluster_headlines(headlines, threshold=0.3)