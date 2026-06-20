# AI News Agent

A lightweight automation agent that fetches the day's top AI news, summarizes it using Google's Gemini API, and delivers the summary directly to a Telegram chat.

## What it does

1. **Fetches** the top 5 AI-related headlines from Google News (via RSS) for the past 24 hours.
2. **Summarizes** them into a short, engaging digest using Gemini 2.0 Flash — formatted for easy reading on mobile, with emojis and a closing motivational quote.
3. **Delivers** the summary as a Telegram message via a Telegram bot.

## Tech stack

- `feedparser` — RSS feed parsing for Google News
- `google-generativeai` — Gemini API for summarization
- `python-telegram-bot` — Telegram Bot API client
- `python-dotenv` — environment variable management for local development

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/SID-sai/ai-news-agent.git
cd ai-news-agent
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Get your API keys

- **Gemini API key**: https://aistudio.google.com/apikey
- **Telegram bot token**: message [@BotFather](https://t.me/BotFather) on Telegram, run `/newbot`, follow the prompts
- **Telegram chat ID**: message your new bot once, then visit `https://api.telegram.org/bot<YOUR_BOT_TOKEN>/getUpdates` to find your chat ID in the response

### 4. Configure environment variables

Create a `.env` file in the project root (this file is gitignored and will never be committed):

```
GEMINI_API_KEY=your_gemini_key_here
TELEGRAM_BOT_TOKEN=your_telegram_bot_token_here
TELEGRAM_CHAT_ID=your_telegram_chat_id_here
```

### 5. Run it

```bash
python main.py
```

If everything is configured correctly, you should receive a summarized AI news digest on Telegram within a few seconds.

## Project structure

```
ai-news-agent/
├── main.py            # Core agent logic: fetch → summarize → send
├── requirements.txt    # Python dependencies
├── .gitignore
└── README.md
```

## Status

Functional prototype. Runs on-demand via `python main.py`. Potential next steps: scheduling via cron / GitHub Actions for daily automated delivery, multi-source news aggregation, configurable topics beyond AI.

## Security note

API keys and tokens are loaded exclusively from environment variables (`.env`, gitignored) — never hardcoded in source. If you fork this repo, generate your own keys; do not reuse any keys that may have previously been exposed in earlier commits of this project.
