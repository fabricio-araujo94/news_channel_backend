import os
from unittest.mock import MagicMock, patch

# Ensure dummy environment variables for config module imports
os.environ.setdefault("TELEGRAM_CHANNEL", "@testchannel")
os.environ.setdefault("TELEGRAM_TOKEN", "123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11")
# Valid dummy JWT structure for supabase client initialization
DUMMY_JWT = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODIzOTQwMDB9.dummy_signature"
os.environ.setdefault("SUPABASE_URL", "https://xyzcompany.supabase.co")
os.environ.setdefault("SUPABASE_KEY", DUMMY_JWT)
