# ZambiaVotePulse

**ZambiaVotePulse** is a civic‑tech platform from **UcheloAI Labs** to track and predict candidate popularity ahead of Zambia’s **August 2026** elections.

This repository includes:
- Data collection (Google Trends, news, Twitter/X) — with mock/offline mode
- Sentiment analysis (VADER, BERT placeholder), NER mentions
- Forecasting (Prophet, ARIMA, ensemble placeholder)
- Streamlit dashboard
- Automation (scheduler + GitHub Actions)
- Outreach (weekly reports, press kit)
- Utilities (config, logging, candidate profiles)

## Quickstart (offline mock demo)
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Generate mock data
python data_pipeline/google_trends_scraper.py --mock
python data_pipeline/news_scraper.py --mock
python data_pipeline/twitter_scraper.py --mock

# Run sentiment + forecasting
python sentiment_analysis/vader_sentiment.py --mock
python forecasting/prophet_model.py --mock

# Launch dashboard
streamlit run dashboard/app.py
```

When ready to go live, disable `--mock` and add API keys in `utils/config.py`. 
