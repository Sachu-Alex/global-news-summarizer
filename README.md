# 📰 Global News Tracker

A Python-based pipeline that scrapes news from Google News, clusters similar headlines, and generates concise summaries using Hugging Face models.

---

## 🚀 Features

- 🔍 Scrapes trending headlines from Google News
- 🧠 Clusters related headlines using sentence embeddings
- ✍️ Summarizes each cluster via Hugging Face Transformers
- 💾 Saves both raw data and summaries in JSON format
- 🖼️ Includes a UI script (`app_ui.py`) for visual output (optional)

---

## 📁 Project Structure

```

global-news-tracker/
├── app/
│   ├── **init**.py
│   ├── scraper.py           # Scrapes articles from Google News
│   ├── summarizer.py        # Summarizes news clusters
│   ├── topics.py            # Performs clustering
│   └── utils.py             # Save/load utilities
├── data/
│   ├── raw/                 # (Optional) Raw backups by date
│   └── summaries/           # (Optional) Past summaries by date
├── .env                     # API keys (if using Hugging Face Hub)
├── app_ui.py                # Optional UI script
├── main.py                  # Main script to run the pipeline
├── latest_summary.json      # 📄 Latest summary output
├── raw_articles.json        # 📄 Latest scraped articles
├── requirements.txt         # Python dependencies
└── README.md                # You're here!

````

---

## 🛠 Setup Instructions

1. **Clone this repo**

```bash
git clone https://github.com/your-username/global-news-tracker.git
cd global-news-tracker
````

2. **Create & activate virtual environment**

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```

3. **Install required packages**

```bash
pip install -r requirements.txt
```

---

## ▶️ How to Run

```bash
python main.py
```

This will:

* Scrape Google News
* Cluster headlines
* Generate summaries
* Save:

  * `raw_articles.json` – all scraped articles
  * `latest_summary.json` – generated summary

---

## 📦 Dependencies

Listed in `requirements.txt`:

* `requests`
* `beautifulsoup4`
* `python-dotenv`
* `sentence-transformers`
* `torch`
* *(Optional: `openai` — only needed if you're using OpenAI models)*

---

## 🧠 Models Used

* **Clustering Embeddings:** `sentence-transformers/all-MiniLM-L6-v2`
* **Summarization Model:** Hugging Face (e.g., `sshleifer/distilbart-cnn-12-6` or similar)

Update the summarizer in `summarizer.py` as needed.

---

## 📌 Optional Improvements

* [ ] Add timestamped output saving
* [ ] Implement web UI with Streamlit/Gradio
* [ ] Add logging and error tracking
* [ ] Automate daily summaries via CRON/Task Scheduler

---

## 📄 License

MIT License — feel free to use and modify.

---

## 🙌 Credits

Developed by \[Your Name] — combining NLP, scraping, and clustering to track the world's news smarter 📊🌍.

```


