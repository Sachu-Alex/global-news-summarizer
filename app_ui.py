import streamlit as st
import json
import os
import subprocess

SUMMARY_FILE = "latest_summary.json"

st.set_page_config(page_title="🌍 Global News Topic Tracker", layout="centered")
st.title("🌍 Global News Topic Tracker")
st.markdown("Track and summarize trending topics scraped from Google News using LLMs.")

# Button to run the pipeline
if st.button("🔄 Refresh Summaries"):
    with st.spinner("Running summarizer pipeline..."):
        result = subprocess.run(["python", "main.py"], capture_output=True, text=True)

        if result.returncode != 0:
            st.error("❌ Pipeline failed.")
            st.text(result.stderr)
        else:
            st.success("✅ Summaries updated successfully.")
            st.text(result.stdout)

# Load and display summaries
summaries = []
if os.path.exists(SUMMARY_FILE):
    try:
        with open(SUMMARY_FILE, "r", encoding="utf-8") as f:
            content = f.read().strip()
            summaries = json.loads(content) if content else []
    except json.JSONDecodeError as e:
        st.error(f"❌ Failed to parse summary file: {e}")

# Show results
if summaries:
    for idx, item in enumerate(summaries):
        st.markdown(f"### 📌 Topic #{idx + 1}")
        st.markdown(f"**🧠 Summary:** {item['summary']}")
        with st.expander("📰 Headlines in this cluster"):
            for headline in item["cluster"]:
                st.markdown(f"- {headline}")
        st.markdown("---")
else:
    st.info("ℹ️ No summaries available. Click refresh to generate.")
