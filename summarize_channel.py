#!/usr/bin/env python3
"""
summarize_channel.py  –  YouTube-transcript → DeepSeek-via-OpenRouter summariser
---------------------------------------------------------------------------
1.  pip install openai youtube-transcript-api
2.  export OPENROUTER_API_KEY="sk-or-v1-xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx"
3.  python summarize_channel.py
"""

import os
import openai                       # still use the OpenAI SDK
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api.formatters import TextFormatter

# ------------------------------------------------------------------
# 1.  Point the OpenAI client at OpenRouter instead of OpenAI
# ------------------------------------------------------------------
openai.api_base = "https://openrouter.ai/api/v1"
openai.api_key  = os.getenv("OPENROUTER_API_KEY")      # same env var name keeps it simple
if not openai.api_key:
    raise RuntimeError("OPENROUTER_API_KEY env variable not set")

# ------------------------------------------------------------------
# 2.  Helper functions (unchanged signatures)
# ------------------------------------------------------------------
def fetch_transcript(video_id: str) -> str | None:
    """Return plain-text transcript or None."""
    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        return TextFormatter().format_transcript(transcript)
    except Exception as exc:
        print(f"[transcript] {exc}")
        return None


def summarize_text(text: str) -> str | None:
    """Call DeepSeek-Chat through OpenRouter."""
    try:
        resp = openai.ChatCompletion.create(
            model="deepseek/deepseek-chat",   # ← DeepSeek on OpenRouter
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user",   "content": f"Summarise the following text:\n\n{text}"}
            ],
            max_tokens=500,
            temperature=0.3
        )
        return resp.choices[0].message.content.strip()
    except Exception as exc:
        print(f"[summarise] {exc}")
        return None


def process_video(url: str) -> None:
    """Fetch transcript → summarise → print."""
    vid = url.split("v=")[-1].split("&")[0]
    print(f"[info] processing {url}")

    transcript = fetch_transcript(vid)
    if not transcript:
        print("[error] transcript unavailable")
        return

    summary = summarize_text(transcript)
    if summary:
        print("\n--- Summary ---\n", summary, "\n---------------\n")
    else:
        print("[error] summarisation failed")


# ------------------------------------------------------------------
# 3.  CLI entry-point
# ------------------------------------------------------------------
if __name__ == "__main__":
    url = input("Enter YouTube video URL: ").strip()
    if url:
        process_video(url)
