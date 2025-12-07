import streamlit as st
from utils import fetch_article, summarize_text, fake_news_check

st.title("📰 Automated News Summarizer & Fake News Detector")

url = st.text_input("Enter a news article URL:")

if st.button("Summarize"):
    if not url:
        st.warning("Please enter a URL first!")
    else:
        article = fetch_article(url)
        st.subheader("Article Text")
        st.write(article)

        summary = summarize_text(article)
        st.subheader("Summary")
        st.write(summary)

        fact_check = fake_news_check(article)
        st.subheader("Fake News Check")
        st.write(fact_check)
