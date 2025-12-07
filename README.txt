Automated News Summarizer & Fake News Detector
===============================================

This project fetches news articles from a URL, summarizes them using OpenAI, 
and performs a basic fake news check.

---

Requirements:
-------------
- Python 3.10 or higher
- pip
- Virtual environment (venv)
- OpenAI API key

---

Setup Instructions:
------------------

1. Open Command Prompt (or terminal) and navigate to the project folder:
   Example:
   C:\> cd C:\Users\YourUsername\Desktop\project

2. Create a virtual environment:
   python -m venv venv

3. Activate the virtual environment:
   - On Windows (Command Prompt):
     venv\Scripts\activate.bat
   - On Windows (PowerShell):
     venv\Scripts\Activate.ps1
   - On macOS/Linux:
     source venv/bin/activate

4. Install all required packages:
   pip install -r requirements.txt

   If requirements.txt is not available, run:
   pip install openai requests beautifulsoup4 streamlit httpx>=0.23.0,<1

5. Run the application:
   streamlit run app.py

6. Enter a news article URL in the input box and wait for the summary 
   and fake news check.

---

Notes:
------
- Make sure your OpenAI API key is set in `utils.py`:
  openai.api_key = "YOUR_API_KEY"

- Each time you reopen the project, reactivate the virtual environment 
  before running the app.

---

Troubleshooting:
----------------
- If 'streamlit' or other packages are not recognized, ensure the virtual 
  environment is activated.
- For PowerShell users, if you get an execution policy error, run:
  Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
