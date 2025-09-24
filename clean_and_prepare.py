# clean_and_prepare.py
"""Cleaning helpers for the CORD-19 metadata."""
import pandas as pd
import numpy as np

def clean_metadata(df):
    """Return a cleaned copy with key derived columns:
    - publish_time -> datetime and pub_year
    - abstract_word_count
    - journal_clean (from journal or source_x)
    """
    df = df.copy()

    # Convert publish_time to datetime
    if 'publish_time' in df.columns:
        df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
        df['pub_year'] = df['publish_time'].dt.year
    else:
        df['pub_year'] = np.nan

    # Abstract word count
    if 'abstract' in df.columns:
        df['abstract'] = df['abstract'].fillna('')
        df['abstract_word_count'] = df['abstract'].astype(str).apply(lambda x: len(x.split()))
    else:
        df['abstract_word_count'] = np.nan

    # Journal/source cleaning
    if 'journal' in df.columns:
        df['journal_clean'] = df['journal'].fillna('Unknown').astype(str).str.strip()
    elif 'source_x' in df.columns:
        df['journal_clean'] = df['source_x'].fillna('Unknown').astype(str).str.strip()
    else:
        df['journal_clean'] = 'Unknown'

    # Ensure title exists
    if 'title' not in df.columns:
        df['title'] = ''

    return df

if __name__ == '__main__':
    import sys
    try:
        df = pd.read_csv('metadata.csv', dtype=str, nrows=100000)
    except FileNotFoundError:
        print('metadata.csv not found. Place the file in the project root.')
        sys.exit(1)
    df_clean = clean_metadata(df)
    print(df_clean[['publish_time','pub_year','journal_clean','abstract_word_count']].head())

