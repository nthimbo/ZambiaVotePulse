import streamlit as st
import pandas as pd
from pathlib import Path

from utils.config import RAW_DIR, PROCESSED_DIR

st.set_page_config(page_title='ZambiaVotePulse', layout='wide')
st.title('🇿🇲 ZambiaVotePulse — UcheloAI Labs')
st.caption('Tracking popularity, sentiment, and forecasts ahead of Zambia’s August 2026 elections.')

gt_path = RAW_DIR / 'google_trends.csv'
news_path = RAW_DIR / 'news.csv'
tw_path = RAW_DIR / 'twitter.csv'
sent_weekly = PROCESSED_DIR / 'sentiment_weekly.csv'
forecast_path = PROCESSED_DIR / 'popularity_forecast.csv'

def load(path):
    return pd.read_csv(path) if path.exists() else pd.DataFrame()

tab1, tab2, tab3 = st.tabs(['📈 Popularity', '😊 Sentiment', '🔮 Forecasts'])

with tab1:
    st.subheader('Weekly Popularity (Google Trends)')
    df = load(gt_path)
    if df.empty:
        st.info('No data found. Run the mock pipeline first.')
    else:
        cand = st.selectbox('Candidate', sorted(df['candidate'].unique()))
        sd = df[df['candidate']==cand].sort_values('week_start')
        st.line_chart(sd.set_index('week_start')['interest'])
        st.dataframe(sd)

with tab2:
    st.subheader('Weekly Sentiment (Twitter & News)')
    df = load(sent_weekly)
    if df.empty:
        st.info('No sentiment found. Run VADER step first.')
    else:
        cand = st.selectbox('Candidate ', sorted(df['candidate'].unique()), key='sent')
        sd = df[df['candidate']==cand].sort_values('week_start')
        st.line_chart(sd.set_index('week_start')['sentiment_score'])
        st.dataframe(sd)

with tab3:
    st.subheader('Popularity Forecast')
    df = load(forecast_path)
    if df.empty:
        st.info('No forecast found. Run forecasting step first.')
    else:
        cand = st.selectbox('Candidate  ', sorted(df['candidate'].unique()), key='fc')
        sd = df[df['candidate']==cand].sort_values('date')
        st.line_chart(sd.set_index('date')[['prediction','lower','upper']])
        st.dataframe(sd)
