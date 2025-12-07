# 📰 Automated News Summarizer & Fake News Detector

A beginner‑friendly Streamlit app that:
- Summarizes any news article from a URL  
- Performs a basic fake‑news credibility check  
- Extracts article content using BeautifulSoup  
- Uses OpenAI API for summarization  

## 🚀 How to Run

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Add Your OpenAI API Key  
Open *utils.py* and replace:
```
YOUR_API_KEY
```

### 3. Run the App
```bash
streamlit run app.py
```

## 📌 Features
- URL-based article extraction  
- Clean summary generation  
- Basic fake-news detection heuristic  
