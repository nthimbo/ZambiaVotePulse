import argparse, pandas as pd
from utils.config import RAW_DIR, PROCESSED_DIR
from utils.logging import get_logger

logger = get_logger('vader_sentiment')

# Minimal lexicon approach (offline). Replace later with nltk VADER when online.
POS = {'love','great','excellent','win','transparency','praise','progress'}
NEG = {'terrible','bad','corruption','criticized','delay','concern'}

def score_text(t: str) -> float:
    if not isinstance(t, str):
        return 0.0
    toks = [x.strip('.,!?').lower() for x in t.split()]
    pos = sum(1 for x in toks if x in POS)
    neg = sum(1 for x in toks if x in NEG)
    tot = pos + neg
    return 0.0 if tot == 0 else (pos - neg) / tot

def main(mock: bool):
    tw = pd.read_csv(RAW_DIR / 'twitter.csv')
    news = pd.read_csv(RAW_DIR / 'news.csv')

    tw['sentiment'] = tw['text'].apply(score_text)
    news['sentiment'] = news['headline'].apply(score_text)

    agg_tw = tw.groupby(['candidate','week_start'], as_index=False)['sentiment'].mean().rename(columns={'sentiment':'tw_sent'})
    agg_news = news.groupby(['candidate','week_start'], as_index=False)['sentiment'].mean().rename(columns={'sentiment':'news_sent'})

    out = pd.merge(agg_tw, agg_news, on=['candidate','week_start'], how='outer')
    out['sentiment_score'] = out[['tw_sent','news_sent']].mean(axis=1)

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    out.to_csv(PROCESSED_DIR / 'sentiment_weekly.csv', index=False)
    logger.info(f'Sentiment weekly saved: {PROCESSED_DIR / "sentiment_weekly.csv"}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--mock', action='store_true')
    args = parser.parse_args()
    main(args.mock)
