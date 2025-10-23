from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / 'data'
RAW_DIR = DATA_DIR / 'raw'
PROCESSED_DIR = DATA_DIR / 'processed'

# Runtime flags
DEFAULT_GEO = 'ZM'  # Zambia
MOCK_SEED = 42

# API keys / tokens (fill when going live)
TWITTER_BEARER_TOKEN = None
NEWS_SITES = ['https://www.lusakatimes.com', 'https://zambianobserver.com', 'https://dailynationzambia.com']

# Forecast horizon (weeks)
FORECAST_WEEKS = 12
