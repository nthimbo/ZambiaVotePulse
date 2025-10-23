import argparse, random, datetime as dt
import pandas as pd
from pathlib import Path
from utils.config import RAW_DIR, DEFAULT_GEO, MOCK_SEED
from utils.logging import get_logger

logger = get_logger('google_trends_scraper')

def generate_mock():
    random.seed(MOCK_SEED)
    today = dt.date.today()
    start = today - dt.timedelta(weeks=16)
    candidates = ['Candidate A','Candidate B','Candidate C']
    rows = []
    for c in candidates:
        base = random.uniform(25, 55)
        for w in range(16):
            week_start = start + dt.timedelta(weeks=w)
            noise = random.uniform(-5, 5)
            val = max(0.0, base + 0.7*w + noise)
            rows.append({'candidate': c, 'source': 'google_trends', 'week_start': week_start, 'interest': round(val, 2)})
    df = pd.DataFrame(rows)
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    out = RAW_DIR / 'google_trends.csv'
    df.to_csv(out, index=False)
    logger.info(f'Mock Google Trends saved: {out}')

def main(mock: bool):
    if mock:
        generate_mock()
    else:
        # TODO: implement real pytrends integration with geo=DEFAULT_GEO
        raise NotImplementedError('Real Google Trends integration not yet implemented. Use --mock.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--mock', action='store_true')
    args = parser.parse_args()
    main(args.mock)
