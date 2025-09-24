        # Findings & Reflection

        ## Findings (example)

        - Many records in `metadata.csv` can have missing or inconsistent `publish_time`; parsing produced `NaT` for some rows.
- The bulk of COVID-19 research records cluster around 2020–2021 in most snapshots of the dataset.
- A handful of preprint servers and major journals tend to dominate the counts (example: bioRxiv, medRxiv — depends on snapshot).
- Common words in titles typically include: "covid", "sars", "coronavirus", "disease", "clinical".

## Challenges

- The full metadata file is large and can cause memory issues on low-RAM machines.
- Date formats and missing dates require careful parsing and handling.
- Abstract text sometimes contains formatting / escaped characters that need cleaning for advanced text analysis.

## Next steps

- Use `dask.dataframe` or chunked processing to handle the full CSV in low-memory environments.
- Improve text analysis with stopword removal, lemmatization, and TF-IDF.
- Add caching and larger dataset handling to the Streamlit app for production use.
