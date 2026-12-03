import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

class Config:
    BASE_DIR = BASE_DIR

    # 1. Branding & Site Identity
    SITE_NAME = os.getenv("SITE_NAME", "LedgerSpur")
    SITE_URL = os.getenv("SITE_URL", "https://ledgerspur.com")
    TAGLINE = "Smart Money. Sharper Moves."
    DESCRIPTION = "Unbiased US personal finance guides, high-yield savings reviews, credit card rewards, and wealth-building strategies."
    LOCALE = "en-US"
    NICHE = "US Personal Finance, Credit Cards, High-Yield Banking & Wealth Strategy"
    GA_MEASUREMENT_ID = os.getenv("GA_MEASUREMENT_ID", "G-PE4Z3PJMYV")

    # 2. Gemini AI Engine
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
    GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.6-flash")

    # 3. Static Site Directory Layout
    POSTS_DIR = BASE_DIR / "posts"
    CATEGORIES_DIR = BASE_DIR / "categories"
    PAGES_DIR = BASE_DIR / "pages"
    ASSETS_DIR = BASE_DIR / "assets"
    TOPICS_FILE = BASE_DIR / "topics.json"
    HISTORY_FILE = BASE_DIR / "history.json"
    BUFFER_FILE = BASE_DIR / "buffer_pool.json"
    SOCIAL_OUTBOX_FILE = BASE_DIR / "social_outbox.json"
    FEED_FILE = BASE_DIR / "feed.xml"
    SOCIAL_FEED_FILE = BASE_DIR / "social_feed.json"

    # 4. Multi-Channel Social & Webhook Distribution
    SOCIAL_WEBHOOK_URL = os.getenv("SOCIAL_WEBHOOK_URL", "")
    DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL", "")
    TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
    TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")
