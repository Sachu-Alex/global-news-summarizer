"""
Utility Functions Module
========================

This module provides utility functions for data persistence and file operations.
It handles saving processed news data and summaries to JSON files for storage
and later analysis.

Features:
- Save summarized news data to JSON files
- Save raw article data for backup
- UTF-8 encoding support for international characters
- Pretty-printed JSON output for readability

Dependencies:
- json: For JSON serialization and file operations

Author: Global News Tracker
"""

import json
import os
from datetime import datetime


def save_summary(data, filename="latest_summary.json"):
    """
    Save summarized news data to a JSON file.
    
    This function saves the processed and summarized news clusters to a JSON file
    for persistence and later analysis. The data includes both the original
    headlines and their AI-generated summaries.
    
    Args:
        data (list): List of dictionaries containing cluster and summary data.
                    Each dict should have keys: 'cluster' and 'summary'
        filename (str, optional): Output filename. Defaults to "latest_summary.json"
        
    Example:
        >>> summary_data = [
        ...     {
        ...         "cluster": ["Headline 1", "Headline 2"], 
        ...         "summary": "AI-generated summary"
        ...     }
        ... ]
        >>> save_summary(summary_data)
        >>> # Saves to latest_summary.json
        
    Note:
        The file is saved with UTF-8 encoding to support international characters
        and pretty-printed with 2-space indentation for readability.
    """
    try:
        # Create data directory if it doesn't exist
        data_dir = "data/summaries"
        os.makedirs(data_dir, exist_ok=True)
        
        # Add metadata to the saved data
        output_data = {
            "generated_at": datetime.now().isoformat(),
            "total_clusters": len(data),
            "clusters": data
        }
        
        # Save to main filename (latest_summary.json)
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
        
        # Also save timestamped version in data directory
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
        timestamped_filename = f"{data_dir}/summary_{timestamp}.json"
        with open(timestamped_filename, "w", encoding="utf-8") as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
            
        print(f"✓ Summary saved to {filename} and {timestamped_filename}")
        
    except Exception as e:
        print(f"[Error] Failed to save summary: {e}")


def save_raw_articles(data, filename="raw_articles.json"):
    """
    Save raw article data to a JSON file for backup purposes.
    
    This function stores the original, unprocessed article data scraped
    from news sources. This serves as a backup and allows for reprocessing
    with different parameters if needed.
    
    Args:
        data (list): List of dictionaries containing raw article data.
                    Each dict should have keys like 'title', 'link', etc.
        filename (str, optional): Output filename. Defaults to "raw_articles.json"
        
    Example:
        >>> articles = [
        ...     {"title": "News Headline", "link": "https://example.com"},
        ...     {"title": "Another Headline", "link": "https://example2.com"}
        ... ]
        >>> save_raw_articles(articles)
        >>> # Saves to raw_articles.json
        
    Note:
        Like save_summary(), this function also creates timestamped backups
        in the data/raw directory for historical tracking.
    """
    try:
        # Create data directory if it doesn't exist
        data_dir = "data/raw"
        os.makedirs(data_dir, exist_ok=True)
        
        # Add metadata to the saved data
        output_data = {
            "scraped_at": datetime.now().isoformat(),
            "total_articles": len(data),
            "articles": data
        }
        
        # Save to main filename (raw_articles.json)
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
        
        # Also save timestamped version in data directory
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M")
        timestamped_filename = f"{data_dir}/raw_{timestamp}.json"
        with open(timestamped_filename, "w", encoding="utf-8") as f:
            json.dump(output_data, f, indent=2, ensure_ascii=False)
            
        print(f"✓ Raw articles saved to {filename} and {timestamped_filename}")
        
    except Exception as e:
        print(f"[Error] Failed to save raw articles: {e}")


def load_latest_summary(filename="latest_summary.json"):
    """
    Load the latest summary data from JSON file.
    
    Args:
        filename (str, optional): Input filename. Defaults to "latest_summary.json"
        
    Returns:
        dict: Loaded summary data or None if file doesn't exist
    """
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"[Warning] Summary file {filename} not found")
        return None
    except Exception as e:
        print(f"[Error] Failed to load summary: {e}")
        return None