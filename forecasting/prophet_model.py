import argparse, pandas as pd, numpy as np
from utils.config import RAW_DIR, PROCESSED_DIR, FORECAST_WEEKS
from utils.logging import get_logger

logger = get_logger('prophet_model')

def simple_linear_forecast(df):
    # df: columns [candidate, week_start, interest]
    out = []
    for cand, g in df.groupby('candidate'):
        g = g.sort_values('week_start').reset_index(drop=True)
        g['t'] = range(len(g))
        if len(g) < 2:
            continue
        x = g['t'].values.reshape(-1,1)
        y = g['interest'].values
        # simple OLS
        b1 = np.cov(x.flatten(), y, bias=True)[0,1] / (np.var(x, ddof=0) + 1e-9)
        b0 = float(y.mean() - b1 * x.mean())
        resid = y - (b0 + b1*x.flatten())
        sd = float(resid.std())
        # forecast
        last_t = g['t'].iloc[-1]
        for h in range(1, FORECAST_WEEKS+1):
            t = last_t + h
            pred = b0 + b1 * t
            out.append({
                'candidate': cand,
                'date': pd.to_datetime(g['week_start'].iloc[-1]) + pd.Timedelta(weeks=h),
                'prediction': float(pred),
                'lower': float(pred - 1.96*sd),
                'upper': float(pred + 1.96*sd)
            })
    return pd.DataFrame(out)

def main(mock: bool):
    gt = pd.read_csv(RAW_DIR / 'google_trends.csv')
    fc = simple_linear_forecast(gt)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    fc.to_csv(PROCESSED_DIR / 'popularity_forecast.csv', index=False)
    logger.info(f'Forecast saved: {PROCESSED_DIR / "popularity_forecast.csv"}')

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--mock', action='store_true')
    args = parser.parse_args()
    main(args.mock)
