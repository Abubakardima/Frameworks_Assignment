# analysis_visuals.py
"""Plotting and analysis utilities for the assignment."""
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from collections import Counter
import re
from wordcloud import WordCloud

sns.set(style='whitegrid')

def plot_publications_over_time(df):
    """Return a matplotlib Figure showing publications by year."""
    year_counts = df['pub_year'].dropna().astype(int).value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(8,4))
    ax.bar(year_counts.index.astype(int), year_counts.values)
    ax.set_xlabel('Year')
    ax.set_ylabel('Number of publications')
    ax.set_title('Publications by Year')
    plt.tight_layout()
    return fig

def top_journals_bar(df, top_n=20):
    counts = df['journal_clean'].value_counts().head(top_n)
    fig, ax = plt.subplots(figsize=(10,6))
    sns.barplot(x=counts.values, y=counts.index, ax=ax)
    ax.set_xlabel('Number of papers')
    ax.set_title(f'Top {top_n} Journals / Sources')
    plt.tight_layout()
    return fig

def most_common_title_words(df, top_n=50):
    titles = df['title'].dropna().astype(str).str.lower()
    words = []
    for t in titles:
        tokens = re.findall(r"\w+", t)
        words.extend([w for w in tokens if len(w) > 2])
    counter = Counter(words)
    return counter.most_common(top_n)

def plot_wordcloud_from_titles(df):
    titles = ' '.join(df['title'].dropna().astype(str).tolist())
    if not titles.strip():
        raise ValueError('No titles available to build wordcloud.')
    wc = WordCloud(width=800, height=400, collocations=False).generate(titles)
    fig, ax = plt.subplots(figsize=(12,6))
    ax.imshow(wc, interpolation='bilinear')
    ax.axis('off')
    plt.tight_layout()
    return fig

if __name__ == '__main__':
    # Demo: load a small sample, clean, and plot (requires metadata.csv)
    try:
        import pandas as pd
        from clean_and_prepare import clean_metadata
        df = pd.read_csv('metadata.csv', dtype=str, nrows=50000)
        df = clean_metadata(df)
        fig = plot_publications_over_time(df)
        fig.savefig('pubs_by_year.png')

    except FileNotFoundError:
        print('metadata.csv not found for demo. Place it in the project root to run demo.')

