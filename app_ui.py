"""
Global News Tracker - Streamlit Web Interface
=============================================

This module provides a user-friendly web interface for the Global News Tracker
using Streamlit. Users can run the news summarization pipeline and view results
through an interactive web dashboard.

Features:
- One-click pipeline execution
- Real-time progress indicators
- Interactive display of news clusters and summaries
- Expandable sections for detailed headline viewing
- Clean, responsive design with emojis for better UX

Dependencies:
- streamlit: Web interface framework
- json: For loading summary data
- os: For file system operations
- subprocess: For running the main pipeline

Author: Global News Tracker
"""

import streamlit as st
import json
import os
import subprocess
from datetime import datetime

# Configuration
SUMMARY_FILE = "latest_summary.json"

# Page configuration
st.set_page_config(
    page_title="🌍 Global News Topic Tracker", 
    page_icon="🌍",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Main header
st.title("🌍 Global News Topic Tracker")
st.markdown("""
**Track and summarize trending topics from global news sources**

This tool automatically scrapes news from Google News, groups similar headlines 
using AI clustering, and generates concise summaries for each topic.
""")

# Add some visual separation
st.markdown("---")

# Control Panel
st.subheader("📋 Control Panel")

# Create columns for better layout
col1, col2 = st.columns([1, 2])

with col1:
    # Button to run the pipeline
    if st.button("🔄 Refresh Summaries", use_container_width=True):
        with st.spinner("🔍 Scraping news and generating summaries..."):
            # Run the main pipeline script
            result = subprocess.run(
                ["python", "main.py"], 
                capture_output=True, 
                text=True,
                cwd=os.getcwd()  # Ensure correct working directory
            )

            # Display results based on pipeline success/failure
            if result.returncode != 0:
                st.error("❌ Pipeline execution failed!")
                st.code(result.stderr, language="text")
            else:
                st.success("✅ News summaries updated successfully!")
                # Show pipeline output in an expandable section
                with st.expander("📄 Pipeline Output"):
                    st.code(result.stdout, language="text")
                # Force page refresh to show new data
                st.rerun()

with col2:
    # Display last update info if file exists
    if os.path.exists(SUMMARY_FILE):
        try:
            # Get file modification time
            mod_time = datetime.fromtimestamp(os.path.getmtime(SUMMARY_FILE))
            st.info(f"🕒 Last updated: {mod_time.strftime('%Y-%m-%d %H:%M:%S')}")
        except Exception:
            st.info("🕒 Summary file available")

# Add visual separation
st.markdown("---")

# Load and display summaries
st.subheader("📊 News Summary Results")

summaries = []
metadata = {}

# Load summary data from JSON file
if os.path.exists(SUMMARY_FILE):
    try:
        with open(SUMMARY_FILE, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if content:
                data = json.loads(content)
                # Handle both old format (direct list) and new format (with metadata)
                if isinstance(data, list):
                    summaries = data
                else:
                    summaries = data.get("clusters", [])
                    metadata = {
                        "generated_at": data.get("generated_at"),
                        "total_clusters": data.get("total_clusters", len(summaries))
                    }
    except json.JSONDecodeError as e:
        st.error(f"❌ Failed to parse summary file: {e}")
    except Exception as e:
        st.error(f"❌ Error loading summaries: {e}")

# Display summary statistics if available
if metadata:
    st.markdown(f"**📈 Statistics:** {metadata.get('total_clusters', 0)} topic clusters identified")
    if metadata.get('generated_at'):
        gen_time = datetime.fromisoformat(metadata['generated_at'].replace('Z', '+00:00'))
        st.markdown(f"**⏰ Generated:** {gen_time.strftime('%Y-%m-%d %H:%M:%S')}")

# Display the news summaries
if summaries:
    st.markdown("### 🗞️ Topic Clusters")
    
    # Display each cluster
    for idx, item in enumerate(summaries):
        # Create a card-like container for each topic
        with st.container():
            st.markdown(f"#### 📌 Topic #{idx + 1}")
            
            # Display the AI-generated summary
            summary_text = item.get('summary', 'No summary available')
            st.markdown(f"**🧠 AI Summary:**")
            st.markdown(f"> {summary_text}")
            
            # Show headlines in an expandable section
            cluster = item.get('cluster', [])
            with st.expander(f"📰 View all headlines ({len(cluster)} articles)", expanded=False):
                if cluster:
                    for i, headline in enumerate(cluster, 1):
                        st.markdown(f"{i}. {headline}")
                else:
                    st.markdown("*No headlines available*")
            
            # Add separator between topics
            st.markdown("---")
            
    # Add summary footer
    st.markdown(f"**Total Topics Found:** {len(summaries)}")
    
else:
    # No summaries available
    st.info("""
    ℹ️ **No summaries available yet.**
    
    Click the "🔄 Refresh Summaries" button above to:
    1. Scrape the latest news from Google News
    2. Group similar headlines into topics
    3. Generate AI-powered summaries
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 0.8em;'>
    Global News Tracker • Powered by AI • Built with Streamlit
</div>
""", unsafe_allow_html=True)