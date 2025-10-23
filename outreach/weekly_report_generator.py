import pandas as pd
from utils.config import PROCESSED_DIR

def generate_markdown():
    sent = pd.read_csv(PROCESSED_DIR / 'sentiment_weekly.csv') if (PROCESSED_DIR / 'sentiment_weekly.csv').exists() else None
    fc = pd.read_csv(PROCESSED_DIR / 'popularity_forecast.csv') if (PROCESSED_DIR / 'popularity_forecast.csv').exists() else None

    md = ['# ZambiaVotePulse — Weekly Report']
    if sent is not None and not sent.empty:
        top = sent.groupby('candidate')['sentiment_score'].mean().sort_values(ascending=False)
        md.append('## Sentiment Overview')
        md.append(top.to_markdown())
    if fc is not None and not fc.empty:
        md.append('## Forecast Snapshot (next weeks)')
        md.append(fc.groupby('candidate')['prediction'].mean().sort_values(ascending=False).to_markdown())
    return '\n\n'.join(md)

if __name__ == '__main__':
    print(generate_markdown())
