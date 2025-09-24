# app_streamlit.py
import streamlit as st
import pandas as pd
from analysis_visuals import plot_publications_over_time, top_journals_bar, plot_wordcloud_from_titles
from clean_and_prepare import clean_metadata

st.set_page_config(layout='wide', page_title='CORD-19 Data Explorer')
st.title('CORD-19 Data Explorer')
st.write('Simple exploration of COVID-19 research papers using `metadata.csv`.')

@st.cache_data
def load_data(path='metadata.csv', nrows=50000):
    df = pd.read_csv(path, dtype=str, nrows=nrows)
    df = clean_metadata(df)
    # Safely convert pub_year to numeric (integers), invalid values become NaN
    if 'pub_year' in df.columns:
        df['pub_year_numeric'] = pd.to_numeric(df['pub_year'], errors='coerce')
    return df

# Load data (default uses a subset for speed). Remove nrows to load full file.
try:
    df = load_data()
except FileNotFoundError:
    st.error('metadata.csv not found in the app folder. Please download it and place it in the project root.')
    st.stop()

# Sidebar filters
years = sorted(df['pub_year_numeric'].dropna().unique()) if 'pub_year_numeric' in df.columns else []
if years:
    min_year = int(min(years))
    max_year = int(max(years))
else:
    min_year, max_year = 2019, 2022

year_range = st.sidebar.slider('Select year range', min_year, max_year, (min_year, max_year))
journal_options = ['All'] + list(df['journal_clean'].value_counts().head(25).index)
selected_journal = st.sidebar.selectbox('Journal (Top 25)', options=journal_options)

# Apply filters safely
mask = (df['pub_year_numeric'].notnull()) & \
       (df['pub_year_numeric'] >= year_range[0]) & \
       (df['pub_year_numeric'] <= year_range[1])
filtered = df[mask].copy()
if selected_journal != 'All':
    filtered = filtered[filtered['journal_clean'] == selected_journal]

st.subheader('Publications over time (filtered)')
try:
    fig1 = plot_publications_over_time(filtered)
    st.pyplot(fig1)
except Exception as e:
    st.write('Could not plot publications over time:', e)

st.subheader('Top journals (filtered)')
try:
    fig2 = top_journals_bar(filtered, top_n=15)
    st.pyplot(fig2)
except Exception as e:
    st.write('Could not plot top journals:', e)

st.subheader('Wordcloud (from titles, filtered)')
try:
    fig3 = plot_wordcloud_from_titles(filtered)
    st.pyplot(fig3)
except Exception as e:
    st.write('Could not build wordcloud (maybe no titles in filtered set):', e)

st.subheader('Sample of data (filtered)')
st.dataframe(filtered[['publish_time','pub_year','journal_clean','title']].head(200))

st.write('---')
