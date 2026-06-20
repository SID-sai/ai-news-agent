import feedparser
import google.generativeai as genai
import asyncio
from telegram import Bot
import os
from dotenv import load_dotenv

load_dotenv()


GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

# --- STEP 1: FETCH NEWS ---
def get_ai_news():
    print("Searching for news...")
    # RSS Feed for Google News searching "Artificial Intelligence"
    rss_url = "https://news.google.com/rss/search?q=Artificial+Intelligence+when:1d&hl=en-US&gl=US&ceid=US:en"
    feed = feedparser.parse(rss_url)
    
    news_items = []
    
    if not feed.entries:
        return None
        
    for entry in feed.entries[:5]:
        title = entry.title
        link = entry.link
        news_items.append(f"- {title}: {link}")
    
    return "\n".join(news_items)

# --- STEP 2: SUMMARIZE WITH AI ---
def summarize_news(news_text):
    print("Asking Gemini to summarize...")
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-2.0-flash')
    
    prompt = f"""
    You are a tech reporter. Here are today's top AI headlines:
    {news_text}
    
    Write a short, exciting summary for a Telegram message.
    - Use emojis 🤖🚀
    - Keep it under 200 words.
    - Bullet points are good.
    - End with a motivating quote for a developer.
    """
    
    response = model.generate_content(prompt)
    return response.text

# --- STEP 3: SEND TO TELEGRAM ---
async def send_telegram_message(message):
    print(f"Sending message to {TELEGRAM_CHAT_ID}...")
    bot = Bot(token=TELEGRAM_BOT_TOKEN)
    await bot.send_message(chat_id=TELEGRAM_CHAT_ID, text=message)

# --- MAIN EXECUTION ---
if __name__ == "__main__":
    print("--- Starting Agent ---")
    raw_news = get_ai_news()
    
    if raw_news:
        try:
            summary = summarize_news(raw_news)
            asyncio.run(send_telegram_message(summary))
            print("--- Success! Check your phone! ---")
        except Exception as e:
            print(f"Error occurred: {e}")
    else:
        print("No news found today.")