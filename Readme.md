## 📰 News Fetcher using Python
This is a Python project that fetches and displays the latest news headlines based on your preferred category using the NewsAPI.
---

## 🚀 Features
-Fetches real-time news from NewsAPI
-Lets you search for news by category (e.g., technology, sports, health, etc.)
-Displays the headline and a link to read the full article
---

## 🛠️ Requirements
-Python 3.x
-requests library
-Install requests if you don’t have it already:

pip install requests
---

## ▶️ How to Run
-Clone or download the project.
-Get a free API key from NewsAPI
-Replace the api variable in the code with your key.
-Replace the url with the correct NewsAPI endpoint. Example:

url = f"https://newsapi.org/v2/everything?q={query}&apiKey={api}"

-Run the script:
python news_fetcher.py

---

## 📌 Example Output
What type of news are you interested in today?: technology  

1. AI Breakthrough in 2025 https://example.com/ai-news  

-------------------------------------

2. New Smartphone Launch https://example.com/phone-news  

-------------------------------------

---

## 📖 Notes
You need an active internet connection to fetch news.
The free NewsAPI plan has request limits.