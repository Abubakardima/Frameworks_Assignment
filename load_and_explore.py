# load_and_explore.py
"""Load CORD-19 metadata and perform quick exploration."""
import pandas as pd

def load_metadata(path='metadata.csv', nrows=None):
    """Load metadata.csv. Use nrows for quick testing or development."""
    df = pd.read_csv(path, dtype=str, nrows=nrows)
    return df

def quick_info(df, n=5):
    print('Shape:', df.shape)
    print('\nColumns and dtypes:')
    print(df.dtypes)
    print('\nFirst {} rows:'.format(n))
    print(df.head(n))
    print('\nMissing values (top columns):')
    print(df.isnull().sum().sort_values(ascending=False).head(20))

if __name__ == '__main__':
    # Example usage: python load_and_explore.py
    try:
        df = load_metadata(nrows=200000)  # set nrows=None to load full file
    except FileNotFoundError:
        print('metadata.csv not found in the working directory. Please download it from Kaggle and place it here.')
    else:
        quick_info(df)

