import os
from pathlib import Path

EMAIL_URL = os.environ.get("EMAIL_URL", "https://ucchat.to/mail/")
USERNAME = os.environ.get("EMAIL_USER", "admin@icarehha.com")
PASSWORD = os.environ.get("EMAIL_PASS", "@iCareHHagency1978")

FOLDER_SELECTOR = os.environ.get("FOLDER_SELECTOR", "SIGNED ORDERS")

DOWNLOADS_DIR = Path(__file__).parent / "downloads"
BENCHMARK_DIR = Path(__file__).parent / "benchmarks"
PROCESSED_FILE = BENCHMARK_DIR / "processed_messages.json"
LAST_SEEN_FILE = BENCHMARK_DIR / "last_seen.json"
