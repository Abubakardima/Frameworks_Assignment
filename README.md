# Frameworks_Assignment — CORD-19 Data Explorer

This project contains a step-by-step solution for the assignment using the CORD-19 `metadata.csv` file.

## Files
- `requirements.txt` — required Python packages
- `load_and_explore.py` — load dataset and basic exploration
- `clean_and_prepare.py` — cleaning and derived columns
- `analysis_visuals.py` — plotting and analysis helpers
- `app_streamlit.py` — Streamlit app
- `report.md` — short findings and reflections
- `.gitignore` — ignore large files like `metadata.csv`

## Quick start (local)
1. Clone or unzip the project folder.

2. Install requirements (use a virtual environment):

   ```bash
   pip install -r requirements.txt
   ```

3. Download `metadata.csv` from the CORD-19 dataset (Kaggle) and place it in the project root.

4. Run the Streamlit app (sample uses a subset by default):

   ```bash
   streamlit run app_streamlit.py
   ```

5. Or run the scripts individually for exploration and plotting.

## Notes
- `app_streamlit.py` loads `nrows=50000` by default for performance; remove `nrows` to load the entire CSV.
- Do not commit `metadata.csv` to GitHub if it's large; instead add a short note in the README telling users to download it themselves.
