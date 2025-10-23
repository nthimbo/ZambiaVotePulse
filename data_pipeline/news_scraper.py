import argparse, random, datetime as dt
import pandas as pd
from pathlib import Path
from utils.config import RAW_DIR, MOCK_SEED
from utils.logging import get_logger

logger = get_logger('news_scraper')

MOCK_HEADLINES = [
    'Candidate A promises economic reforms in Lusaka rally',
    'Candidate B criticized for policy delays',
    'Candidate C gains momentum after debate',
    'Analysts praise transparency push by Candidate A',
    'Debate sparks social media buzz for Candidate B',
    'Editorial: Can Candidate C sustain growth?'
]

def generate_mock():
    random.seed(MOCK_SEED+1)
    today = dt.date.today()
    start = today - dt.timedelta(weeks=16)
    candidates = ['Candidate A','Candidate B','Candidate C']
    rows = []
    for w in range(16):
        week_start = start + dt.timedelta(weeks=w)
        for cand in candidates:
            for _ in range(random.randint(3,6)):
                headline = random.choice(MOCK_HEADLINES)
                rows.append({
                    'candidate': cand,
                    'source': 'news',
                    'week_start': week_start,
                    'headline': headline
                })
    df = pd.DataFrame(rows)
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    out = RAW_DIR / 'news.csv'
    df.to_csv(out, index=False)
    logger.info(f'Mock news saved: {out}')

def main(mock: bool):
    if mock:
        generate_mock()
    else:
        # TODO: implement real scraping (respect robots.txt and ToS)
        raise NotImplementedError('Real news scraping not implemented. Use --mock.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--mock', action='store_true')
    args = parser.parse_args()
    main(args.mock)
