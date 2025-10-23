import argparse, random, datetime as dt
import pandas as pd
from utils.config import RAW_DIR, MOCK_SEED
from utils.logging import get_logger

logger = get_logger('twitter_scraper')

def generate_mock():
    random.seed(MOCK_SEED+2)
    today = dt.date.today()
    start = today - dt.timedelta(weeks=16)
    candidates = ['Candidate A','Candidate B','Candidate C']
    rows = []
    for w in range(16):
        week_start = start + dt.timedelta(weeks=w)
        for cand in candidates:
            n = random.randint(50, 200)
            for i in range(n):
                text = random.choice([
                    f'I love the plans of {cand}!',
                    f'{cand} policy looks terrible to me.',
                    f'Not sure about {cand} yet, but hopeful.',
                    f'{cand} addresses corruption concerns.',
                    f'Win for {cand}? Transparency matters.'
                ])
                rows.append({
                    'candidate': cand,
                    'source': 'twitter',
                    'week_start': week_start,
                    'text': text
                })
    df = pd.DataFrame(rows)
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    out = RAW_DIR / 'twitter.csv'
    df.to_csv(out, index=False)
    logger.info(f'Mock twitter saved: {out}')

def main(mock: bool):
    if mock:
        generate_mock()
    else:
        # TODO: implement real Twitter API v2 or snscrape fallback
        raise NotImplementedError('Real Twitter scraping not implemented. Use --mock.')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--mock', action='store_true')
    args = parser.parse_args()
    main(args.mock)
