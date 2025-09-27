# yt-summarizer
Distilling knowledge from YouTube into a structured knowledge base.

Automatically extracts transcripts from YouTube videos, summarizes them using AI, and creates a structured knowledge base. Ideal for turning a channel’s content into digestible insights.

---

## 🚀 Features

- Fetch transcripts from YouTube videos using [`youtube-transcript-api`](https://pypi.org/project/youtube-transcript-api/).
- Summarize transcripts using **DeepSeek Chat v3.1 (free)** via [OpenRouter](https://openrouter.ai/deepseek/deepseek-chat-v3.1:free).  
- Save summaries locally for building a knowledge base.  
- Can be extended to process multiple videos from a channel.

---

## 🛠️ Prerequisites

- Python 3.8+
- Install dependencies:

```bash
pip install youtube-transcript-api requests

OpenRouter API Key: Sign up at OpenRouter and get your free API key.
Set your API key in environment variables:
export OPENROUTER_API_KEY="your-api-key-here"
