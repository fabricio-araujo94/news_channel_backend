import os
from dotenv import load_dotenv

load_dotenv()

CHANNEL = os.getenv("TELEGRAM_CHANNEL")
TOKEN = os.getenv("TELEGRAM_TOKEN")
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

MAX_ITEMS_PER_FEED = 20
DAYS_TO_KEEP = 3

if not CHANNEL:
    raise ValueError("TELEGRAM_CHANNEL is required")

if not TOKEN:
    raise ValueError("TELEGRAM_TOKEN is required")

if not SUPABASE_URL:
    raise ValueError("SUPABASE_URL is required")

if not SUPABASE_KEY:
    raise ValueError("SUPABASE_KEY is required")
