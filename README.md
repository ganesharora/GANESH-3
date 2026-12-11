# 👗 StyleSense – Fashion & Design Chatbot

A Streamlit chatbot that answers questions about fashion, styling, and design
(outfit ideas, color matching, trends, fabrics, wardrobe building, fashion design basics).

## Features
- Streaming chat interface with history
- Sidebar style profile (category, budget, occasion)
- Quick-prompt buttons and clear-chat option
- Fashion-focused system prompt

## Setup
```bash
git clone https://github.com/<your-username>/Fashion-Design-chatbot.git
cd Fashion-Design-chatbot
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env          # add your Gemini API key (free at https://aistudio.google.com/apikey)
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Push this repo to GitHub.
2. Go to share.streamlit.io → New app → select repo, main file `app.py`.
3. In Advanced settings → Secrets, add: `GEMINI_API_KEY = "your_key"`

## Project structure
```
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── .streamlit/config.toml
└── README.md
```
