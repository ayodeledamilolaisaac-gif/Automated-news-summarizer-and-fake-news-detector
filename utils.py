import requests
from bs4 import BeautifulSoup
import openai
from dotenv import load_dotenv
import os

# Load OpenAI API key from .env
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

# ----------------------------
# Fetch article text from URL
# ----------------------------
def fetch_article(url):
    try:
        page = requests.get(url, timeout=10)
        page.raise_for_status()
        soup = BeautifulSoup(page.text, 'html.parser')
        paragraphs = soup.find_all('p')
        text = " ".join([p.get_text() for p in paragraphs])
        return text
    except Exception as e:
        return f"Failed to fetch article: {e}"

# ----------------------------
# Summarize text
# ----------------------------
def summarize_text(text):
    if not text.strip():
        return "No text to summarize."

    # Try OpenAI first
    if openai.api_key:
        try:
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a helpful news summarizer."},
                    {"role": "user", "content": f"Summarize this news article:\n{text}"}
                ],
                temperature=0.5
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"OpenAI summarization failed: {e}")

    # ----------------------------
    # Local summarization fallback (simple, NLTK-free)
    # ----------------------------
    try:
        # Split text into sentences using periods
        sentences = text.split('. ')
        # Take first 5 sentences or fewer if short article
        summary_sentences = sentences[:5]
        summary = '. '.join(summary_sentences)
        if summary and not summary.endswith('.'):
            summary += '.'
        return summary
    except Exception as e:
        return f"Summary unavailable (local summarizer error): {e}"

# ----------------------------
# Basic fake news heuristic
# ----------------------------
def fake_news_check(text):
    if len(text.split()) < 150:
        return "⚠️ This article looks very short and may be unreliable."
    return "✔️ No obvious signs of fake news detected (basic heuristic)."
